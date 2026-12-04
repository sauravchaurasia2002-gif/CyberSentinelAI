
from backend.app.agents.openai_client import (
    get_openai_client,
    get_openai_model
)


def test_openai_connection():
    try:
        client = get_openai_client()
        model = get_openai_model()

        response = client.responses.create(
            model=model,
            input="Reply with exactly: CyberSentinel AI OpenAI connection successful."
        )

        print("\nOpenAI API connection successful!")
        print("Model:", model)
        print("Response:", response.output_text)

    except Exception as error:
        print("\nOpenAI API connection failed.")
        print("Error:", str(error))


if __name__ == "__main__":
    test_openai_connection()
