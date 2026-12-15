
import os
from google import genai

api_key = "AQ.Ab8RN6L0zVEfoiCzbWeco1mkw6L6RVRwmJvclAmdWleG-JXNWw"

client = genai.Client(api_key=api_key)

try:
    response = client.interactions.create(
        model="gemini-3.5-flash-lite",
        input="Say hello in one sentence."
    )

    print("Gemini connection successful!")
    print(response.output_text)

except Exception as e:
    print("Gemini connection failed:")
    print(type(e).__name__, e)
