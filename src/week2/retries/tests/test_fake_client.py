def test_fake_client_returns_recorded_response(fake_client):
    response = fake_client.generate("Explain Python")

    assert response.text == "Python is a programming language."
    assert response.input_tokens == 10
    assert response.output_tokens == 8