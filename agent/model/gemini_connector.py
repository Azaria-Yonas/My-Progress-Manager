from google import genai
from google.genai import types
from config import GEMINI_KEY



class GeminiModel:
    def __init__(self, model = "gemini-2.5-flash"):
        self.client = genai.Client(api_key=GEMINI_KEY)
        self.model = model



    def test_connection(self, questions):

        response = self.client.models.generate_content (
            model=self.model,
            contents=questions,
            config=types.GenerateContentConfig(
                system_instruction="Answer the question minimally."
            )
        )

        response = response.text

        print(response)
        return response


    def ask(self, message):

        response = self.client.models.generate_content (
            model=self.model,
            contents=message["input"],
            config=types.GenerateContentConfig(
                system_instruction=str(message["instructions"])
            )
        )

        return response



if __name__ == "__main__":

    test_model = GeminiModel()

    test_model.test_connection("Can you write me haiku about Ai agents?")
