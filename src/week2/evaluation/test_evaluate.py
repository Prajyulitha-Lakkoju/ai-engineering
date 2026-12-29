
from src.week2.evaluation.evaluate import (
    compare_field,
    evaluate_predictions,
)


def test_string_comparison_is_case_insensitive():
    assert compare_field("Google", "google") is True


def test_skill_comparison_ignores_order():
    expected = ["Python", "SQL", "FastAPI"]
    predicted = ["FastAPI", "Python", "SQL"]

    assert compare_field(expected, predicted) is True


def test_different_values_return_false():
    assert compare_field(1200000, 1500000) is False


def test_none_values_match():
    assert compare_field(None, None) is True


def test_missing_field_counts_as_incorrect():
    expected = {
        "title": "AI Engineer",
        "salary_min": None,
    }

    predicted = {
        "title": "AI Engineer",
    }

    result = evaluate_predictions(expected, predicted)

    assert result["field_results"]["title"] is True
    assert result["field_results"]["salary_min"] is False
    assert result["accuracy"] == 50.0


def test_accuracy_calculation():
    expected = {
        "title": "AI Engineer",
        "company": "Google",
        "salary_min": 1200000,
    }

    predicted = {
        "title": "AI Engineer",
        "company": "Microsoft",
        "salary_min": 1200000,
    }

    result = evaluate_predictions(expected, predicted)

    assert result["correct_fields"] == 2
    assert result["total_fields"] == 3
    assert result["accuracy"] == 66.67
