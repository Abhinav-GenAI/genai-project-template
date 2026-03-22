# LLM Evaluation & Testing Framework

A comprehensive framework for evaluating and testing Large Language Models across multiple dimensions.

## Features

- **Multiple Evaluators:** Accuracy, Coherence, Relevance, Safety, Bias
- **Standard Metrics:** BLEU, ROUGE, BERTScore, Perplexity, LLM-as-Judge
- **Benchmarks:** MMLU, HellaSwag, TruthfulQA, Custom benchmarks
- **Testing Suites:** Adversarial, Robustness, Regression testing
- **Comprehensive Reporting:** HTML, JSON, CSV reports with visualizations

## Project Structure

```
llm_evaluation_framework/
├── config/                 # Configuration files
├── src/                    # Source code
│   ├── evaluators/         # Evaluation modules
│   ├── metrics/            # Metric implementations
│   ├── benchmarks/         # Benchmark implementations
│   ├── datasets/           # Dataset management
│   ├── models/             # Model wrappers
│   ├── testing/            # Testing suites
│   ├── reporting/          # Report generation
│   └── utils/              # Utilities
├── data/                   # Test sets and results
├── experiments/            # Experiment tracking
├── reports/                # Generated reports
└── tests/                  # Unit tests
```

## Getting Started

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run evaluation:**
   ```bash
   python scripts/run_evaluation.py --model gpt-4 --benchmark mmlu
   ```

3. **Generate report:**
   ```bash
   python scripts/generate_report.py --experiment exp001
   ```

## Supported Evaluations

- **Accuracy:** Exact match, F1 score
- **Coherence:** Logical consistency
- **Relevance:** Answer relevance to query
- **Safety:** Harmful content detection
- **Bias:** Demographic bias detection

## Metrics

- BLEU: Translation quality
- ROUGE: Summarization quality  
- BERTScore: Semantic similarity
- Perplexity: Language modeling quality
- LLM-as-Judge: GPT-4 based evaluation
