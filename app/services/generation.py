import google.generativeai as genai
from app.core.config import settings

class GenerationService:

    def __init__(self):
        genai.configure(api_key=settings.GEMINI_API_KEY)
        self.model = genai.GenerativeModel("gemini-1.5-pro")

    def generate(self, query, context_chunks):
        
        context = "\n\n".join([c.payload["text"] for c in context_chunks])

        if not context:
            return "Not in textbook."

        prompt = f"""
            You are answering from a textbook.

            Context:
            {context}

            Question:
            {query}

            Rules:
            - Use only context.
            - Cite page markers.
            - If not found say: Not in textbook.
            """
        
        try:
            response = self.model.generate_content(
                prompt,
                generation_config={
                    "temperature": 0
                }
            )
            return response.text
    
        except Exception:
            return "Generation error"