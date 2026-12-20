from pathlib import Path
import json



AGENT_LEVEL_TOOLS = Path(__file__).resolve().parent / "tools_chat.json"



def ask_user(question: str, wb, queue):

    wb.send(question)

    user_response = queue.listen()

    return user_response



def increase_thinking_ability():
    return "Not Available at the moment"



TOOLS = {
    "ask_user": { "function": ask_user,"user_id": False},
    "wakeup_orchestrator": {"function": increase_thinking_ability,"user_id": False}
}



class Tools():
    """This class manages the tools for the agent"""

    def __init__(self):
        self.definitions = []
        self.registry = {}
        self.adefinitions = []
        self.aregistry = TOOLS
        self.aload()

    def aload(self):
        with open(AGENT_LEVEL_TOOLS, "r") as f:
            self.adefinitions = json.load(f)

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

    tools = Tools()
    print(tools.get_definitions())
    print(tools.get_registry())
