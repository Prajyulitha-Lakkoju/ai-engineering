
# Prompt Engineering Experiment – Failure Log

## Experiment setup

- Model: Groq (`openai/gpt-oss-20b`)
- Dataset: 5 job postings
- Prompt variants: Zero-shot, Few-shot, Strict
- Total extraction attempts: 15

## Results

| Prompt variant | Successful extractions | Observed errors |
|---|---:|---:|
| Zero-shot | 5/5 | 0 |
| Few-shot | 5/5 | 0 |
| Strict | 5/5 | 0 |

## Observations

1. All three prompt variants produced identical outputs for the five test postings.
2. Missing salary fields were correctly returned as null.
3. Missing remote information was correctly returned as null.
4. Explicit remote=false was correctly extracted as false.
5. Salary values were consistently represented in LPA in the final run.
6. No hallucinated fields were observed in this dataset.

## Failures and limitations

- No extraction hallucinations were observed in this experiment.
- An earlier run returned salary values in rupees instead of LPA for one posting. This inconsistency did not reproduce in the final run.
- The dataset contains only five relatively straightforward postings.
- Ambiguous salary descriptions and misleading job descriptions were not tested.

## Conclusion

For this small dataset, all three prompt strategies performed equally well.

Few-shot examples and strict instructions did not produce measurable improvements over zero-shot prompting.

More challenging test cases are needed before concluding that the prompt strategies are equally reliable.
