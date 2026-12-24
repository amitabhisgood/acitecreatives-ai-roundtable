import os
import json
import time
from abc import ABC, abstractmethod

from google import genai
from google.genai.errors import ServerError

class LLMProvider(ABC):

    @abstractmethod
    def generate(self, prompt: str) -> str:
        pass


class GeminiProvider(LLMProvider):

    def __init__(self):
        api_key = os.environ["GEMINI_API_KEY"]
        self.model = os.getenv(
            "GEMINI_MODEL",
            "gemini-3.5-flash-lite"
        )
        self.client = genai.Client(api_key=api_key)

    def generate(self, prompt: str) -> str:

        max_attempts = 3

        for attempt in range(max_attempts):
            try:
                response = self.client.models.generate_content(
                    model=self.model,
                    contents=prompt,
                    config={
                        "response_mime_type": "application/json"
                    }
                )

                return response.text or ""

            except ServerError as exc:

                if getattr(exc, "code", None) != 503:
                    raise

                if attempt == max_attempts - 1:
                    raise

                wait_time = 2 ** (attempt + 1)

                print(
                    f"Gemini temporarily unavailable. "
                    f"Retrying in {wait_time} seconds..."
                )

                time.sleep(wait_time)

        return ""
    

class MockLLMProvider(LLMProvider):

    def generate(self, prompt: str) -> str:
        mock_output = {
            "executive_summary": "Mock AI response: Analysis completed.",
            "findings": [
                "Mock AI response: Key business finding."
            ],
            "recommendations": [
                "Mock AI response: Recommended business action."
            ],
            "assumptions": [
                "Mock AI response: Assumption requiring validation."
            ],
            "risks": [
                "Mock AI response: Potential implementation risk."
            ],
            "kpis": [
                "Mock AI response: Measure monthly conversion rate."
            ],
            "action_plan": [
                "Mock AI response: Define the first action."
            ],
            "evidence": [
                {
                    "statement": "WhatsApp booking may reduce appointment friction.",
                    "status": "ai_generated_hypothesis",
                    "source": None
                },
                {
                    "statement": "Current local search demand needs verification.",
                    "status": "requires_validation",
                    "source": None
                }
            ]
        }

        return json.dumps(mock_output)


def get_llm_provider() -> LLMProvider:

    provider = os.getenv("LLM_PROVIDER", "mock").lower()

    if provider == "gemini":
        return GeminiProvider()

    return MockLLMProvider()
