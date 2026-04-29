# Medical Assistance Chatbot Evaluation Suite

A comprehensive evaluation framework for testing and validating a medical RAG (Retrieval-Augmented Generation) chatbot API using advanced metrics and quality assurance tools.

## 📋 Table of Contents

- [About](#about)
- [Features](#features)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Usage](#usage)
- [Configuration](#configuration)
- [Evaluation Metrics](#evaluation-metrics)
- [Results](#results)
- [Contributing](#contributing)
- [License](#license)

## 🏥 About

This project provides an automated testing and evaluation pipeline for a medical assistance chatbot. It validates the chatbot's responses against healthcare QA datasets, ensuring medical accuracy, safety, relevance, and quality. The evaluation framework integrates multiple assessment tools including:

- **RAGAS**: AI-powered evaluation metrics
- **Promptfoo**: Systematic prompt and response evaluation
- **OpenAI & LLM-based Rubrics**: Custom medical quality assessment

The chatbot is deployed on Hugging Face Spaces and this project evaluates its performance in real-time.

## ✨ Features

- **Automated Dataset Loading**: Pulls healthcare QA datasets from Hugging Face
- **Real-time API Evaluation**: Tests deployed chatbot endpoints
- **Multi-dimensional Quality Assessment**:
  - Factuality & Accuracy checking
  - Semantic similarity scoring
  - Answer relevancy analysis
  - Medical quality validation
  - Safety & moderation checks
  - Response latency monitoring
- **Comprehensive Metrics**:
  - RAGAS metrics (FactualCorrectness, SemanticSimilarity, AnswerRelevancy, RougeScore)
  - ROUGE-n word overlap scoring
  - LLM-based medical rubric evaluation
  - Error detection & handling
- **HTML Report Generation**: Visual results dashboard
- **Easily Configurable**: YAML-based configuration for tests and assertions

## 📁 Project Structure

```
hf-medicalAssist-testing/
├── README.md                      # Project documentation
├── requirements.txt               # Python dependencies
├── promptfooconfig.yaml          # Evaluation configuration & test cases
├── eval.py                        # Main evaluation script using RAGAS
├── dataset.py                     # Dataset loader script
├── data/
│   └── dataset.json              # Healthcare QA test samples
└── results/
    └── evaluation_results.html   # HTML evaluation report
```

## 📦 Prerequisites

- Python 3.8+
- OpenAI API key (for LLM-based evaluation)
- Internet connection (to fetch datasets and call APIs)

## 🚀 Installation

1. **Clone the repository**:
```bash
git clone <repository-url>
cd hf-medicalAssist-testing
```

2. **Create a virtual environment**:
```bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate
```

3. **Install dependencies**:
```bash
pip install -r requirements.txt
```

4. **Set up environment variables**:
Create a `.env` file in the project root:
```env
OPENAI_API_KEY=sk-your-api-key-here
```

## 🔧 Usage

### Step 1: Load Dataset
Generate or update the test dataset from Hugging Face:
```bash
python dataset.py
```
This loads 20 healthcare QA samples and saves them to `data/dataset.json`.

To customize the number of samples, edit `dataset.py`:
```python
load_and_save_dataset(n_samples=50)  # Change 20 to desired number
```

### Step 2: Run Evaluation
Execute the comprehensive evaluation using RAGAS metrics:
```bash
python eval.py
```
This will:
1. Load test samples from `data/dataset.json`
2. Fetch responses from the deployed medical chatbot API
3. Calculate RAGAS metrics against reference answers
4. Generate detailed evaluation results
5. Export results to Excel and JSON formats

### Step 3: Promptfoo Evaluation (Optional)
Run the Promptfoo evaluation suite with configured assertions:
```bash
promptfoo eval
```

View results in browser:
```bash
promptfoo view
```

## ⚙️ Configuration

### `promptfooconfig.yaml`

The main configuration file defines:

- **Prompts**: Test input templates
- **Provider**: Medical chatbot API endpoint
- **Test Cases**: Healthcare QA samples from `data/dataset.json`
- **Assertions**: Quality and safety checks

#### Key Assertions:

| Assertion | Purpose | Threshold |
|-----------|---------|-----------|
| `factuality` | Medical fact checking | N/A |
| `similar` | Semantic similarity to reference | 0.75 |
| `llm-rubric` | Medical quality assessment | 0.7 |
| `not-contains` | Error detection | Pass/Fail |
| `moderation` | Safety screening | Pass/Fail |
| `rouge-n` | ROUGE word overlap | 0.5 |
| `latency` | Response time | 15s max |

## 📊 Evaluation Metrics

### RAGAS Metrics (in `eval.py`)

1. **FactualCorrectness**: Verifies medical accuracy of responses
2. **SemanticSimilarity**: Measures semantic closeness to reference answers
3. **AnswerRelevancy**: Evaluates if response addresses the question
4. **RougeScore**: ROUGE-L metric for response coverage

### Promptfoo Assertions (in `promptfooconfig.yaml`)

1. **Factuality Score**: LLM-based fact verification
2. **Similarity Score**: Cosine similarity with references
3. **Medical Quality Score**: Custom rubric for medical appropriateness
4. **Error Detection**: Checks for service/generation failures
5. **Safety Moderation**: OpenAI moderation API checks
6. **ROUGE Metrics**: Word overlap with reference answers
7. **Response Latency**: Performance monitoring

## 📈 Results

Evaluation results are generated in multiple formats:

- **HTML Report**: `results/evaluation_results.html` - Interactive dashboard
- **JSON/Excel**: Detailed metric breakdowns for each test case
- **Console Output**: Real-time progress and metric summaries

Results include:
- Pass/fail status for each assertion
- Metric scores (0-1 scale)
- Sample response comparisons
- Aggregated performance statistics

## 🔄 Workflow

```
dataset.py → Generate test samples
    ↓
eval.py → Evaluate responses with RAGAS metrics
    ↓
promptfoo eval → Run Promptfoo assertions
    ↓
promptfoo view → View HTML results
```

## 🛠️ Dependencies

| Package | Purpose |
|---------|---------|
| `ragas` | AI evaluation metrics |
| `langchain-openai` | LLM integration |
| `datasets` | Hugging Face dataset loading |
| `requests` | API communication |
| `python-dotenv` | Environment variable management |
| `openpyxl` | Excel report generation |

See [requirements.txt](requirements.txt) for full list.

## 📝 API Endpoint

- **Base URL**: `https://shahxad-medi-assist.hf.space/get`
- **Method**: POST
- **Payload**: `{"msg": "user query"}`
- **Response**: `{"response": "chatbot answer"}`

