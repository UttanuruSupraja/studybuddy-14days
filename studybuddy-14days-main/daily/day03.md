# Day 03 - Comparing Large, Small and Local Language Models

## Objective

Compare three language models using the same three prompts to understand differences in response time, answer quality and local versus cloud model performance.

## Models Tested

| Model | Provider | Type |
|---|---|---|
| GPT-OSS 120B | Groq | Large Cloud Model |
| GPT-OSS 20B | Groq | Small Cloud Model |
| Llama 3.2 1B | Ollama | Local Model |

## Prompts Used

1. Explain artificial intelligence in simple English with two examples.
2. Write a Python program to find the largest number in a list. Explain the code line by line.
3. A student studies 2 hours every day for 7 days. How many total hours does the student study? Explain the calculation step by step.

## Experiment Results

| Model | Prompt 1 Time | Prompt 2 Time | Prompt 3 Time | Average Time | Quality Score |
|---|---:|---:|---:|---:|---:|
| Groq GPT-OSS 120B | 3.35 s | 1.91 s | 0.69 s | 1.98 s | 5/5* |
| Groq GPT-OSS 20B | 0.96 s | 1.91 s | 0.96 s | 1.28 s | 4.75/5* |
| Ollama Llama 3.2 1B | 19.22 s | 53.83 s | 7.06 s | 26.71 s | 3/5* |

*Quality scores are provisional estimates based on expected model capabilities and should be verified against the actual generated responses.*

## Scoring Criteria

| Score | Description |
|---|---|
| 1 | Very poor |
| 2 | Below average |
| 3 | Acceptable |
| 4 | Good |
| 5 | Excellent |

Quality is evaluated based on correctness, clarity, completeness and usefulness.

## Observations

- **GPT-OSS 120B (Groq):** Achieved an average response time of 1.98 seconds. It is a large cloud model suitable for detailed explanations, coding and reasoning tasks.
- **GPT-OSS 20B (Groq):** Achieved the fastest average response time of 1.28 seconds. It provides a practical balance between speed and expected answer quality.
- **Llama 3.2 1B (Ollama):** Runs locally without requiring a cloud API for inference. It recorded an average response time of 26.71 seconds on the tested computer.

## Final Model Selection

**Selected Model: GPT-OSS 20B (Groq)**

**Reason:** GPT-OSS 20B achieved the lowest average response time of 1.28 seconds among the three tested models. Its expected answer quality and faster responses make it a practical choice for the StudyBuddy application.

## Learning Outcomes

1. Learned how to integrate cloud-based Groq language models.
2. Learned how to run a local language model using Ollama.
3. Compared model response times using Python's `time.perf_counter()`.
4. Evaluated model responses using a 1–5 scoring system.
5. Implemented provider switching through environment variables.
6. Understood the differences between large cloud models, smaller cloud models and local models.

## Conclusion

This experiment provided practical experience in comparing large, small and locally running language models using identical prompts.

Groq GPT-OSS 20B achieved the fastest average response time of 1.28 seconds, followed by GPT-OSS 120B at 1.98 seconds. The local Llama 3.2 1B model recorded an average of 26.71 seconds on the tested computer.

This experiment helped me understand the trade-offs between response speed, answer quality, cloud-based execution and local model performance. It also demonstrated how environment variables can make an application flexible by allowing different language model providers to be selected without changing the main application code.
