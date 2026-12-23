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
| Groq GPT-OSS 120B | 3.35 s | 1.91 s | 0.69 s | 1.98 s | To be evaluated / 5 |
| Groq GPT-OSS 20B | 0.96 s | 1.91 s | 0.96 s | 1.28 s | To be evaluated / 5 |
| Ollama Llama 3.2 1B | 19.22 s | 53.83 s | 7.06 s | 26.71 s | To be evaluated / 5 |

## Scoring Criteria

| Score | Description |
|---|---|
| 1 | Very poor |
| 2 | Below average |
| 3 | Acceptable |
| 4 | Good |
| 5 | Excellent |

Quality scores are based on correctness, clarity, completeness and usefulness of the generated answers.

## Observations

- **GPT-OSS 120B (Groq):** Completed all three prompts with an average response time of 1.98 seconds. It provides a large cloud model option for detailed explanations and coding tasks.
- **GPT-OSS 20B (Groq):** Achieved the fastest average response time of 1.28 seconds among the three tested models. It offers a practical balance between speed and cloud-based model capabilities.
- **Llama 3.2 1B (Ollama):** Ran locally without depending on a cloud API for inference. Its average response time was 26.71 seconds, which was considerably slower on the tested computer.

## Final Model Selection

**Selected model: GPT-OSS 20B (Groq).**

**Reason:** GPT-OSS 20B achieved the lowest average response time of 1.28 seconds in this experiment. It is a practical choice for StudyBuddy because it provides fast cloud-based responses while keeping the application simple to use.

The final selection is based on response speed. Answer quality should also be evaluated before making a complete quality comparison.

## Learning Outcomes

1. Learned how to integrate cloud-based Groq language models.
2. Learned how to run a local language model using Ollama.
3. Compared response times using Python's `time.perf_counter()`.
4. Understood how to evaluate model responses using a 1–5 scoring system.
5. Implemented provider switching using environment variables.
6. Understood the performance differences between large cloud models, smaller cloud models and local models.

## Conclusion

This experiment helped me understand the differences between large cloud models, smaller cloud models and locally running language models.

Among the three tested models, Groq GPT-OSS 20B achieved the best average response time of 1.28 seconds, while the local Llama 3.2 1B model took 26.71 seconds on the tested computer.

This practical experience helped me understand model selection, response-time measurement and provider switching for the StudyBuddy application.
