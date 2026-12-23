from fetsami.memory import Memory
from fetsami.model.openai_connector import OpenAIModel 
from fetsami.user import User



    


class Agent:
    
    def __init__(self, user, model, memory:  Memory, tool_registry = {} ):
        self.model = model
        self.memory = memory
        self.tool_registry = tool_registry
        self.user_info = user



    def ask(self, message, spit_output = False):
        response = self.model.request({"instructions": self.memory.bootstrap.get_data(), "tools": [], "input": message})
        output = self.model.parsed_response(response)
        if spit_output:
            return output
        # self.history(output, "response")



    def build_message(self, dump_all = False):
        """This function constructs the agents prompt."""

        if dump_all is True:
            return self.memory.dump()

        return 
    

    def call_function(self, uuid, function_name, **kargs):
        """This function executes the agents tools"""
        function = self.tool_registry[function_name]

        if self.tool_registry["uuid"]:
            return function (uuid, **kargs)

        return function(**kargs) 
        























    
