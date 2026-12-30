from fetsami.memory import Memory
# Imports use the full fetsami path so they work when run from the project root.
from fetsami.model.anthropic_connector import AnthropicModel
from fetsami.model.gemini_connector import GeminiModel
from fetsami.model.openai_connector import OpenAIModel
from fetsami.tool.tool import Tool



    


class Agent:
    
    def __init__(self, model: AnthropicModel | GeminiModel | OpenAIModel , memory:  Memory, tool: Tool):
        self.model = model
        self.memory = memory
        self.tool = tool



    def ask(self, message, parse = True):
        return self.model.request({"instructions": self.memory.bootstrap.get_data(), "tools": self.tool.get_definitions(), "input": message})
        



    def build_message(self, dump_all = False):
        """This function constructs the agents prompt."""

        if dump_all is True:
            return self.memory.dump()

        return 
    

    def execute(self, function_calls: list | None = None, ws = None, queue = None):
        """This function executes the agents tools"""



        ############################################################### Need to put in code here that checks if the tools is allowed
        # ws and queue are passed along for reply and ask_user.
        return self.tool.call(function_calls, ws, queue)
        








    
