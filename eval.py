import os
import json
import time
import asyncio
import requests
import pandas as pd
from dotenv import load_dotenv
from openai import AsyncOpenAI

from ragas.llms import llm_factory
from ragas.embeddings.base import embedding_factory
from ragas.metrics.collections import (
    FactualCorrectness,
    SemanticSimilarity,
    AnswerRelevancy,
    RougeScore,
    NonLLMStringSimilarity,
)

load_dotenv()

#  STEP 1: 
print("Loading dataset from data/dataset.json...")
with open("data/dataset.json", "r") as f:
    dataset = json.load(f)
print(f"Loaded {len(dataset)} samples.")

# STEP 2
print("\nFetching responses from medi-assist...")

eval_data = []
for i, sample in enumerate(dataset):
    print(f"[{i+1}/{len(dataset)}] {sample['user_input'][:60]}...")
    try:
        res = requests.post(
            "https://shahxad-medi-assist.hf.space/get",
            json={"msg": sample["user_input"]},
            timeout=30
        )
        response = res.json()["response"]
    except Exception as e:
        print(f"  API Error: {e}")
        response = ""

    eval_data.append({
        "user_input": sample["user_input"],
        "response": response,
        "reference": sample["reference"]
    })
    time.sleep(1)

print("All responses fetched.")

#  STEP 3
openai_client = AsyncOpenAI(api_key=os.getenv("OPENAI_API_KEY"))

evaluator_llm = llm_factory("gpt-4o-mini", client=openai_client)
evaluator_embeddings = embedding_factory(
    "openai",
    model="text-embedding-3-small",
    client=openai_client
)

#STEP 4:
async def score_sample(sample):
    row = {
        "user_input": sample["user_input"],
        "response": sample["response"],
        "reference": sample["reference"],
    }

    metrics_to_run = [
        ("factual_correctness",       FactualCorrectness(llm=evaluator_llm),                                   {"response": sample["response"], "reference": sample["reference"]}),
        ("semantic_similarity",       SemanticSimilarity(embeddings=evaluator_embeddings),                     {"response": sample["response"], "reference": sample["reference"]}),
        ("answer_relevancy",          AnswerRelevancy(llm=evaluator_llm, embeddings=evaluator_embeddings),     {"user_input": sample["user_input"], "response": sample["response"]}),
        ("rouge_score",               RougeScore(),                                                            {"response": sample["response"], "reference": sample["reference"]}),
        ("non_llm_string_similarity", NonLLMStringSimilarity(),                                                {"response": sample["response"], "reference": sample["reference"]}),
    ]

    for metric_name, metric, kwargs in metrics_to_run:
        try:
            print(f"    Running {metric_name}...")
            result = await metric.ascore(**kwargs)
            row[metric_name] = result.value
            print(f"    Done {metric_name}: {result.value}")
        except Exception as e:
            print(f"    Error on {metric_name}: {e}")
            row[metric_name] = None

    return row

#  STEP 5:
async def run_evaluation():
    print("\nRunning RAGAS evaluation...")
    results = []
    for i, sample in enumerate(eval_data):
        print(f"\nEvaluating [{i+1}/{len(eval_data)}] {sample['user_input'][:50]}...")
        row = await score_sample(sample)
        results.append(row)
    return results

results = asyncio.run(run_evaluation())

# STEP 6
os.makedirs("results", exist_ok=True)

df = pd.DataFrame(results)

metric_cols = [
    "factual_correctness",
    "semantic_similarity",
    "answer_relevancy",
    "rouge_score",
    "non_llm_string_similarity"
]

print("\n===== AVERAGE RAGAS SCORES =====")
print(df[metric_cols].mean())

print("\n===== PER QUESTION BREAKDOWN =====")
print(df)

df.to_excel("results/eval_results.xlsx", index=False)
print("\nSaved to results/eval_results.xlsx")