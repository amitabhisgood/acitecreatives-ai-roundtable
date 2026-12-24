import os
from google import genai

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

models = client.models.list()

model_name = next(
    (
        model.name
        for model in models
            if (
                "gemini-3.5-flash-lite" in model.name.lower()
                and "generateContent" in (model.supported_actions or [])
            )            
    ),
    None,
)

if not model_name:
    print("No model supporting content generation was found.")
else:
    print("Testing model:", model_name)

    response = client.models.generate_content(
        model=model_name,
        contents="Reply with: Gemini API connection successful."
    )

    print("Gemini response:", response.text)