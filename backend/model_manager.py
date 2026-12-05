import os
from groq import Groq
from google import genai
from dotenv import load_dotenv

load_dotenv()


class ModelManager:

    def __init__(self):

        self.groq_key = os.getenv("GROQ_API_KEY")
        self.gemini_key = os.getenv("GEMINI_API_KEY")

        self.groq_client = (
            Groq(api_key=self.groq_key)
            if self.groq_key else None
        )

        self.gemini_client = (
            genai.Client(api_key=self.gemini_key)
            if self.gemini_key else None
        )

    def available_providers(self):

        providers = []

        if self.groq_client:
            providers.append("Groq")

        if self.gemini_client:
            providers.append("Gemini")

        return providers

    def generate_with_groq(self, query):

        response = self.groq_client.chat.completions.create(
            model=os.getenv("GROQ_MODEL", "openai/gpt-oss-120b"),
            messages=[{"role": "user", "content": query}],
            temperature=0.3
        )

        return response.choices[0].message.content

    def generate_with_gemini(self, query):

        response = self.gemini_client.models.generate_content(
            model=os.getenv("GEMINI_MODEL", "gemini-2.5-flash"),
            contents=query
        )

        return response.text

    def generate_with_provider(self, query, provider):

        if provider == "Groq" and self.groq_client:
            answer = self.generate_with_groq(query)

        elif provider == "Gemini" and self.gemini_client:
            answer = self.generate_with_gemini(query)

        else:
            raise RuntimeError(f"{provider} is unavailable")

        return {
            "answer": answer,
            "provider": provider,
            "status": "success"
        }

    def generate(self, query, complexity_score=3):

        if complexity_score >= 4:
            providers = ["Gemini", "Groq"]
        else:
            providers = ["Groq", "Gemini"]

        errors = []

        for provider in providers:

            if provider not in self.available_providers():
                continue

            try:
                return self.generate_with_provider(query, provider)

            except Exception as error:
                errors.append(f"{provider}: {str(error)}")

        if not self.available_providers():
            raise RuntimeError("No API keys configured.")

        raise RuntimeError(
            "All available providers failed: " + " | ".join(errors)
        )