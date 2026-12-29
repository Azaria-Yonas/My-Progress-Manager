from pathlib import Path
import json

from fetsami.tool.reply import REPLY, reply
from fetsami.tool.ask_user import ASK_USER, ask_user



TOOLS = {}



def register(definition, function):
    TOOLS[definition["name"]] = {"definition": definition, "function": function}



register(ASK_USER, ask_user)
register(REPLY, reply)



class Tool():
    """This class manages the tools for the agent. 
    
    There are two types of tools:

    1. Agent Level Tools
    These are tools that fetsami has by default, and they include methods such
    as reply, which it uses to send a response to the user. The registry and
    the definitions are kept in self.adefinitions and self.aregistry, the
    prefix a indicating that this is an agent level tool.

    2. Client Level Tools
    These are tools specified by the client invoking fetsami.

    This class also includes a tool call helper, which calls tools with support
    and proper error handling.

    Attributes:

    
    """

    def __init__(self):
        self.definitions = []
        self.registry = {}
        self.adefinitions = [tool["definition"] for tool in TOOLS.values()]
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


    def call(self, call, ws = None, queue = None):                          ## ** Create a different way of handling calls that have complex needs
        """
        ws ->  web socket
        queue -> incoming messages queue
        call -> list(dict())

            call = [
                {"call_id": "call_1", "name": "ask_user", "arguments": {"question": "Which language?", "suggested_response": "Python"}},
                {"call_id": "call_2", "name": "reply",    "arguments": {"reply": "Here's an example..."}}
            ]
        
        """

        functions = [name["name"] for name in call]

        registry = self.get_registry()

        results = {}

        for i, function in enumerate(functions):
            # We loop over each call using the function name as an index. We do this because
            # we don't want to send an error message just because one of the functions was
            # invalid while the rest were legit and would have produced null responses.


            call_id = call[i]["call_id"]
            arguments = call[i]["arguments"]

            if function not in registry:
                # We handle cases in which the function being called is not in the registry
                # by informing the agent and moving on to the next.

                results[call_id] = {"output": None, "error": f"Unknown function: {function}"}
                continue


            # We next check if the parameters given for the function are on par with what is in
            # the definition for each function.

            # We accomplish this by first checking if all the required parameters, as specified by
            # the function's definition, are met.
            # Next, we check to see if the optional parameters that are sent match what is
            # specified by the function's definition.
            # If the agent's response doesn't align, we inform the agent of its error by appending
            # an error statement along with the call_id, and then we move on to the next function.


            definition = registry[function]["definition"]
            params = definition["parameters"]["properties"].keys()
            required_params = definition["parameters"]["required"]
            optional_params = params - required_params


            agrs_given = arguments.keys()

            required_args_given = agrs_given & required_params
            optional_args_given = agrs_given - required_params

            unknown_args = agrs_given - params
            if unknown_args:
                results[call_id] = {"output": None, "error": f"Unknown arguments for {function}: {unknown_args}"}
                continue

            if set(required_args_given) != set(required_params):
                # We inform the agent which required parameters are missing and continue
                # to the next function.
                missing_args = set(required_params) - set(required_args_given)
                results[call_id] = {"output": None, "error": f"Missing required arguments for {function}: {missing_args}"}
                continue



            kwargs = {}

            for arg in required_args_given | optional_args_given:
                value = arguments[arg]
                if value is None:
                    # Some of the functions have default values, so we don't want to pass None.
                    continue
                kwargs[arg] = value

            # reply and ask_user need ws, and ask_user also needs queue. These come from the loop
            # and not from the agent.
            if function in ("reply", "ask_user"):
                kwargs["ws"] = ws
            if function == "ask_user":
                kwargs["queue"] = queue

            try:
                output = registry[function]["function"](**kwargs)
            except Exception as e:
                results[call_id] = {"output": None, "error": f"{type(e).__name__}: {e}"}
                continue

            if not isinstance(output, str):
                output = str(output)

            results[call_id] = {"output": output, "error": None}

        return results




            





        


    


    


if __name__ == "__main__":

    tools = Tool()
    print(tools.get_definitions())
    print(tools.get_registry())




