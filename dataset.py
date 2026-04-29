import json
import os
from datasets import load_dataset

def load_and_save_dataset(n_samples=20):
    print("Loading HuggingFace dataset...")
    ds = load_dataset("adrianf12/healthcare-qa-dataset", split="train")
    
    samples = []
    for row in ds.select(range(n_samples)):
        samples.append({
            "user_input": row["prompt"],
            "reference": row["completion"]
        })
    
    os.makedirs("data", exist_ok=True)
    with open("data/dataset.json", "w") as f:
        json.dump(samples, f, indent=2)
    
    print(f"Saved {len(samples)} samples to data/dataset.json")

if __name__ == "__main__":
    load_and_save_dataset(n_samples=20)
    