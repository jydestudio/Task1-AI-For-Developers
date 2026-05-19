import os
from dotenv import load_dotenv
from openai import OpenAI


load_dotenv()
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
MODEL_NAME = os.getenv("MODEL_NAME")
client = None

if not OPENROUTER_API_KEY:
    print("⚠️ Warning: OPENROUTER_API_KEY not found in environment!")
else:
    print("✅ Successfully loaded API Key")
    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=OPENROUTER_API_KEY,
    )


def generate_response(prompt: str) -> str:
    try:
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=500
        )
        
        return response.choices[0].message.content

    except Exception as e:
        return f"An error occurred: {str(e)}"


if __name__ == "__main__":
    user_input = input("Enter your message: ")
    response = generate_response(user_input)
    print("Response from model:")
    print(response)

    

