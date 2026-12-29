# Week 2 – LLM Evaluation Results

## 1. Objective

Evaluate structured job-posting extraction using different prompt engineering techniques.

The experiment measures:
- Field-level extraction accuracy.
- Effect of prompt engineering.
- Provider inference cost.
- Reliability of structured output.

## 2. Experimental Setup

| Parameter | Configuration |
|---|---|
| Dataset | 10 job postings |
| Provider tested | Groq |
| Model | openai/gpt-oss-20b |
| Output format | Pydantic structured output |
| Prompt variants | Zero-shot, Few-shot, Strict |
| Evaluation framework | Python + Pandas |
| Total extraction attempts | 30 |
| Fields evaluated per prediction | 7 |

## 3. Prompt Variants

| Prompt | Description |
|---|---|
| Zero-shot | Direct instructions without examples |
| Few-shot | Instructions with example inputs and outputs |
| Strict | Explicit extraction and formatting constraints |

## 4. Accuracy Results

### Groq – openai/gpt-oss-20b

| Prompt | Correct Fields | Total Fields | Accuracy |
|---|---:|---:|---:|
| Zero-shot | 55 | 70 | **78.57%** |
| Strict | 54 | 70 | 77.14% |
| Few-shot | 50 | 70 | 71.43% |

**Best-performing prompt: Zero-shot (78.57%)**

### Field-Level Accuracy

| Field | Zero-shot | Few-shot | Strict |
|---|---:|---:|---:|
| Title | 90% | 90% | 100% |
| Company | 100% | 100% | 100% |
| Location | 100% | 100% | 100% |
| Salary Min | 40% | 20% | 20% |
| Salary Max | 40% | 20% | 20% |
| Skills | 100% | 80% | 100% |
| Remote | 80% | 70% | 100% |

## 5. Cost Per Extraction

| Provider | Model | Cost Per Extraction |
|---|---|---:|
| Groq | openai/gpt-oss-20b | Pending measurement |
| Gemini | Gemini model used in experiments | Pending |
| Ollama | llama3.2 | $0 API cost (local inference) |

Groq and Gemini costs should be calculated using actual input/output token usage and the applicable model pricing.

Ollama has no API inference charge, but local hardware and electricity costs still apply.

## 6. Key Observations

1. Zero-shot prompting achieved the highest overall accuracy at 78.57%.
2. Strict prompting achieved 100% accuracy on title, company, location, skills, and remote fields.
3. Salary extraction was the weakest area across all three prompt variants.
4. Company and location extraction achieved 100% accuracy across all prompt variants.
5. Few-shot prompting did not improve accuracy on this dataset.

## 7. Limitations

- Only 10 job postings were evaluated.
- Results are based on one provider and one model.
- LLM outputs may vary between runs.
- Exact field-level comparison does not capture every possible semantic equivalence.
- Provider cost comparison is incomplete until actual token usage is measured.

## 8. Conclusion

In this experiment, zero-shot prompting achieved the highest overall field-level accuracy of 78.57%, followed closely by strict prompting at 77.14%.

Few-shot prompting achieved 71.43%.

Salary extraction remains the main area for improvement. Future experiments should focus on salary normalization, missing salary values, and clearer extraction instructions.

Further testing across Gemini and Ollama is required before drawing conclusions about provider performance.