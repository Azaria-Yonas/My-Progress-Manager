from anthropic import Anthropic
from config import ANTHROPIC_KEY



class AnthropicModel:
    """I will primarily be using the anthropic model for tasks requiring lots of resoning .""" 

    def __init__(self, model = "claude-opus-5", max_output_tokens = 500):
        self.client = Anthropic(api_key=ANTHROPIC_KEY)
        self.model = model
        self.output = max_output_tokens


    def test_connection(self, questions):

        response = self.client.messages.create (
            model=self.model,
            max_tokens=self.output,
            system="Answer the question minimally.",
            messages=[{"role": "user", "content": questions}]
        )

        text = ""
        for item in response.content:
            if item.type == "text":
                text += item.text

        print(text)
        return text


    def ask(self, message):

        response = self.client.messages.create (
            model=self.model,
            max_tokens=self.output,
            system=str(message["instructions"]),
            messages=[{"role": "user", "content": message["input"]}]
        )

        return response



if __name__ == "__main__":

    test_model = AnthropicModel()

    test_model.test_connection("Can you write me haiku about Ai agents?")





