from pathlib import Path
import json

from fetsami.tool.ask_user import ASK_USER, ask_user
from fetsami.tool.increase_thinking_ability import INCREASE_THINKING_ABILITY, increase_thinking_ability



TOOLS = {}



def register(schema, function, user_id = False):
    TOOLS[schema["name"]] = {"schema": schema, "function": function, "user_id": user_id}



register(ASK_USER, ask_user)
register(INCREASE_THINKING_ABILITY, increase_thinking_ability)



class Tool():
    """This class manages the tools for the agent"""

    def __init__(self):
        self.definitions = []
        self.registry = {}
        self.adefinitions = [tool["schema"] for tool in TOOLS.values()]
        self.aregistry = TOOLS

    def load(self, path, registry):
        if not isinstance(path, Path):
            path = Path(path)

        with open(path, "r") as f:
            self.definitions = json.load(f)

        self.registry = registry

    def get_definitions(self):
        return self.adefinitions + self.definitions

    def get_registry(self):
        return self.aregistry | self.registry




    








if __name__ == "__main__":

    tools = Tool()
    print(tools.get_definitions())
    print(tools.get_registry())
