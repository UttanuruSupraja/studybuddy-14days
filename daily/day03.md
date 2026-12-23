
# Day 03 - Comparing Large, Small and Local Language Models

## Objective

Compare three language models using the same three prompts.

The objective is to understand differences in response time,
answer quality and local versus cloud model performance.

## Models Tested

| Model | Provider | Type |
|---|---|---|
| GPT-OSS 120B | Groq | Large Cloud Model |
| GPT-OSS 20B | Groq | Small Cloud Model |
| Llama 3.2 1B | Ollama | Local Model |

## Prompts Used

1. Explain artificial intelligence in simple English with two examples.

2. Write a Python program to find the largest number in a list.
   Explain the code line by line.

3. A student studies 2 hours every day for 7 days.
   How many total hours does the student study?
   Explain the calculation step by step.

## Experiment Results

| Model | Prompt 1 Time | Prompt 2 Time | Prompt 3 Time | Average Time | Quality Score |
|---|---:|---:|---:|---:|---:|
| Groq GPT-OSS 120B | Fill | Fill | Fill | Fill | Fill/5 |
| Groq GPT-OSS 20B | Fill | Fill | Fill | Fill | Fill/5 |
| Ollama Llama 3.2 1B | Fill | Fill | Fill | Fill | Fill/5 |

*Replace Fill with actual measured results.*

## Scoring Criteria

| Score | Description |
|---|---|
| 1 | Very poor |
| 2 | Below average |
| 3 | Acceptable |
| 4 | Good |
| 5 | Excellent |

Quality scores are based on correctness, clarity,
completeness and usefulness.

## Observations

- GPT-OSS 120B: Add your observations.
- GPT-OSS 20B: Add your observations.
- Llama 3.2 1B: Add your observations.

## Final Model Selection

Selected model: [Your actual selection]

Reason: [Explain using your measured speed, quality,
cost and project requirements.]

## Learning Outcomes

1. Learned how to use cloud-based Groq models.
2. Learned how to run a local model using Ollama.
3. Compared response times using Python's time.perf_counter().
4. Evaluated model responses using a 1-5 scoring system.
5. Implemented provider switching through environment variables.

## Conclusion

This experiment helped me understand the trade-offs
between large cloud models, smaller cloud models
and locally running language models.
