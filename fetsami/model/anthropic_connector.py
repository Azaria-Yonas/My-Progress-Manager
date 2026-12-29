from anthropic import Anthropic



class AnthropicModel:
    """I will primarily be using the anthropic model for tasks requiring lots of resoning .""" 

    def __init__(self, KEY, model = "claude-opus-5", max_output_tokens = 500, reasoning = None):
        self.client = Anthropic(api_key=KEY)
        self.model = model
        self.reasoning = reasoning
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


    def request(self, message, parsed = None):

        response = self.client.messages.create (
            model=self.model,
            max_tokens=self.output,
            system=str(message["instructions"]),
            messages=[{"role": "user", "content": message["input"]}],
            output_config={"effort": self.reasoning}
        )

        return response



if __name__ == "__main__":
    KEY = "2222"

    test_model = AnthropicModel(KEY)

    test_model.test_connection("Can you write me haiku about Ai agents?")





