
import json
from pathlib import Path

import pandas as pd

from src.week2.llm_clients.groq_client import GroqClient
from src.week2.structured_extractor import StructuredExtractor
from src.week2.evaluation.evaluate import evaluate_predictions
from src.week2.prompt_engineering.schema import PromptJobPosting
from src.week2.prompt_engineering.prompts import (
    ZERO_SHOT_PROMPT,
    FEW_SHOT_PROMPT,
    STRICT_PROMPT,
)


# Load evaluation data
BASE_DIR = Path(__file__).parent

with open(BASE_DIR / "postings.json", encoding="utf-8") as file:
    postings = json.load(file)

with open(BASE_DIR / "ground_truth.json", encoding="utf-8") as file:
    ground_truth = json.load(file)


# Define prompt variants
PROMPTS = {
    "zero_shot": ZERO_SHOT_PROMPT,
    "few_shot": FEW_SHOT_PROMPT,
    "strict": STRICT_PROMPT,
}



def main():
    client = GroqClient()

    extractor = StructuredExtractor(
        client=client,
        model=PromptJobPosting
    )

    results = []

    for posting, expected in zip(postings, ground_truth):
        for prompt_name, prompt_template in PROMPTS.items():

            prompt = prompt_template.format(
                job_text=posting["job_text"]
            )

            expected_data = {
                key: value
                for key, value in expected.items()
                if key != "id"
            }

            try:
                predicted = extractor.extract(prompt)
                predicted_data = predicted.model_dump()

                evaluation = evaluate_predictions(
                    expected_output=expected_data,
                    predicted_output=predicted_data
                )

                error_message = None

            except Exception as error:
                print(f"FAILED: Posting {posting['id']} | {prompt_name}")
                print(f"Reason: {error}")

                evaluation = {
                    "accuracy": 0.0,
                    "correct_fields": 0,
                    "total_fields": len(expected_data)
                }

                error_message = str(error)

            result_row = {
    "posting_id": posting["id"],
    "prompt": prompt_name,
    "accuracy": evaluation["accuracy"],
    "correct_fields": evaluation["correct_fields"],
    "total_fields": evaluation["total_fields"],
    "error": error_message
}

            # Add individual field-level results
            for field, is_correct in evaluation.get("field_results", {}).items():
                result_row[f"{field}_correct"] = is_correct

            results.append(result_row)

            # Save after every prediction
            pd.DataFrame(results).to_csv(
                BASE_DIR / "evaluation_results.csv",
                index=False
            )

            print(
                f"Posting {posting['id']} | {prompt_name} | "
                f"Accuracy: {evaluation['accuracy']}%"
            )

    if not results:
        print("No evaluation results generated. Check the evaluation loop.")
        return

    df = pd.DataFrame(results)

    print("\n========== DETAILED RESULTS ==========")
    print(df.to_string(index=False))

    successful = df[df["error"].isna()]

    if successful.empty:
        print("\nAll LLM calls failed. No prompt comparison is possible.")
    else:
        print("\n========== AVERAGE ACCURACY BY PROMPT ==========")

        summary = (
            successful.groupby("prompt")["accuracy"]
            .mean()
            .sort_values(ascending=False)
        )

        print(summary)
        print("\n========== FIELD-LEVEL ACCURACY ==========")

        field_columns = [
            column for column in successful.columns
            if column.endswith("_correct")
        ]

        field_accuracy = successful.groupby("prompt")[field_columns].mean() * 100

        print(field_accuracy.round(2))

    print(f"\nResults saved to: {BASE_DIR / 'evaluation_results.csv'}")

if __name__ == "__main__":
    main()