
def compare_field(expected, predicted):
    # Normalize strings
    if isinstance(expected, str) and isinstance(predicted, str):
        return expected.strip().casefold() == predicted.strip().casefold()

    # Compare lists without considering order
    if isinstance(expected, list) and isinstance(predicted, list):
        expected_normalized = sorted(
            str(item).strip().casefold() for item in expected
        )
        predicted_normalized = sorted(
            str(item).strip().casefold() for item in predicted
        )
        return expected_normalized == predicted_normalized

    return expected == predicted


def evaluate_predictions(expected_output, predicted_output):
    evaluation_results = {}

    for field, expected_value in expected_output.items():

        # Missing fields must count as incorrect
        if field not in predicted_output:
            evaluation_results[field] = False
            continue

        predicted_value = predicted_output[field]

        evaluation_results[field] = compare_field(
            expected_value,
            predicted_value
        )

    correct_fields = sum(evaluation_results.values())
    total_fields = len(evaluation_results)

    accuracy = (
        round(correct_fields / total_fields * 100, 2)
        if total_fields > 0
        else 0.0
    )

    return {
        "field_results": evaluation_results,
        "correct_fields": correct_fields,
        "total_fields": total_fields,
        "accuracy": accuracy
    }
