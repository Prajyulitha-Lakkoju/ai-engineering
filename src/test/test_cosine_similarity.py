
import pytest
import numpy as np

from src.week1.numpyPractice import cosine_similarity


@pytest.mark.parametrize(
    "vector_a, vector_b, expected",
    [
        ([1, 2], [1, 2], 1.0),
        ([1, 0], [-1, 0], -1.0),
        ([1, 0], [0, 1], 0.0),
        ([2, 2], [4, 4], 1.0),
        ([3, 4], [6, 8], 1.0),
    ]
)
def test_cosine_similarity(vector_a, vector_b, expected):

    result = cosine_similarity(
        np.array(vector_a),
        np.array(vector_b)
    )

    assert result == pytest.approx(expected)


def test_cosine_similarity_with_zero_vector():

    vector_a = np.array([0, 0])
    vector_b = np.array([1, 2])

    with pytest.raises(ValueError):
        cosine_similarity(vector_a, vector_b)


def test_cosine_similarity_with_mismatched_dimensions():

    vector_a = np.array([1, 2])
    vector_b = np.array([1, 2, 3])

    with pytest.raises(ValueError):
        cosine_similarity(vector_a, vector_b)
