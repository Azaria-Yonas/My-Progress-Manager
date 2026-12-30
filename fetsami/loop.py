from fetsami.create_agent import create_agent
from fetsami.agent import Agent







def agentic_loop (agent: Agent, mq, ws, max_itterations=30):

    count = 0
    failed_replies = 0                                                                      # Counts the replies that could not be sent .
    while True and count < max_itterations:
        count+=1

        messages = mq.get_messages()                                                        # Get Messages

        # We stop on an empty queue on the first pass. The later passes continue from the stored history 
        if not messages and count == 1:    
            break

        for message in messages:
            agent.memory.chat_history.append("user", str(message))

        # LLMs are stateless so with every request that we send we need to inform 
        # the agent of what happened in the past
        agent_input = {
            "Chat History": agent.memory.chat_history.get_history(),
            "Agent History": agent.memory.agent_history.get_history()
        }



        agent_response = agent.ask(str(agent_input))                          # Send Request and Get Response

        

        if len(agent_response["function_calls"]) == 0:
            """If the agent is not calling anything it is perceived as a reasoning call. The 
            reasoning call is stored in the agent_history database and injected in the next loop."""

            agent.memory.agent_history.append(agent_response, "reasoning")

            continue

        else:
            function_calls = agent_response["function_calls"]
            function_names = [call["name"] for call in function_calls]
            

            if len(function_calls) == 1 and function_names[0] in ("reply", "ask_user"):
                """The reply function should be used in isolation when the agent has found a conclusive 
                response to the users needs and so should not be accompanied with anyother functions 
                that need to be called. 
                
                Similarly, the ask_user function must only be called in isolation. If there are any other 
                function that needs to be called the agent needs to call them, validate them and then send 
                the repy to the user or ask a question.
                """

                agent.memory.agent_history.append(agent_response, "response")  # !! Utilize more output types

                ## Call function to send reply to the user

                if function_names[0] == "reply":
                    reply = function_calls[0]

                    results = agent.execute(function_calls, ws, mq)


                    # The reply is final, so the loop ends here if it was sent.
                    if results[reply["call_id"]]["error"] is None:
                        agent.memory.chat_history.append("agent", str(reply["arguments"]["reply"]))
                        return

                    # The reply failed, so save the error and let the agent try again on the next pass.
                    agent.memory.agent_history.append(results, "tool_results")

                    failed_replies += 1
                    if failed_replies == 3:
                        return

                else:
                    ask_call = function_calls[0]


                    agent.memory.chat_history.append("agent", str(ask_call["arguments"]["question"]))

                    user_response = agent.execute(function_calls, ws, mq)
                    answer = user_response[ask_call["call_id"]]

                    if answer["error"] is None:
                        agent.memory.chat_history.append("user", answer["output"])

                        answer["output"] = f'You asked: "{ask_call["arguments"]["question"]}". The user answered: "{answer["output"]}"'

                    agent.memory.agent_history.append(user_response, "tool_results")   
                    continue


            else:
                """If there are more than one calls we execute all (except the ask user and the 
                reply function).
                """
                valid_calls = [call for call in function_calls if call["name"] not in ("ask_user", "reply")]

                tool_results = agent.execute(valid_calls)

                for call in function_calls:
                    if call["name"] in ("ask_user", "reply"):
                        tool_results[call["call_id"]] = {
                            "output": None,
                            "error": f"{call['name']} was not run. It must be called on its own, with no other tools."
                        }

                agent.memory.agent_history.append(agent_response, "reasoning")
                agent.memory.agent_history.append(tool_results, "tool_call")

                continue


                



















if __name__ == "__main__":
    """This is a litmus test for fetsami. It simulates a short conversation with the real model, so
    it makes a few API calls and takes about a minute. Run it from the project root:

    python -m fetsami.loop
    """
    from uuid import uuid4
    from fetsami.conversation import Conversation
    from fetsami.message_queue import MessageQueue
    from fetsami.history import initialize_db
    from dotenv import load_dotenv
    import os
    import time

    load_dotenv("fetsami/.env")

    KEY = os.getenv("CHAT_GPT_API_KEY")

    initialize_db()

    uuid = uuid4()

    # The conversation expires after 30 seconds instead of 5 minutes so that we can test it
    sec = 30
    cm = Conversation(sec)
    config = {
        "llm":{  
            "provider": "OpenAI",
            "config":{
                "reasoning": {
                    "default" : "medium",
                    "oscilate": True
                },
                "model" :{
                    "default": "gpt-6-luna",
                    "fallback": "gpt-5-mini"
                },
                "api_key": KEY           
            }
        },       
    }

    mq = MessageQueue(5)

    agent = create_agent(uuid, cm, config)

    # These keep track of what happened so that each test can be checked
    replies = []
    questions = []
    weather_calls = []
    results = {}

    # This is to simulate a client level tool so the 
    # function has a made up answer
    def get_weather():
        weather_calls.append("called")
        print("Tool: get_weather was called")
        return "Heavy rain, 12 degrees celsius"

    GET_WEATHER = {
        "type": "function",
        "name": "get_weather",
        "description": "Get today's weather for the user's location.",
        "parameters": {
            "type": "object",
            "properties": {},
            "required": [],
            "additionalProperties": False
        },
        "strict": True
    }

    agent.tool.definitions = [GET_WEATHER]
    agent.tool.registry = {"get_weather": {"definition": GET_WEATHER, "function": get_weather}}

    def ws(message):
        if isinstance(message, dict):
            questions.append(message["question"])
            print(f'Agent (question): {message["question"]}')

            # just to simulate an actual user taking 2 seconds to answer while the loop is paused
            time.sleep(2)
            print("User (answer): Python")
            mq.add_message("Python")
        else:
            replies.append(message)
            print(f'Agent: {message}')

    def send(*messages):
        for message in messages:
            print(f"User: {message}")
            mq.add_message(message)
        agentic_loop(agent, mq, ws)

    def check(name, passed):
        results[name] = passed
        print(f"\n{name} test {'passed!!!' if passed else 'failed!!!'}\n\n")



    print("\t\tTest 1: Two messages, one reply\n\n")

    send("Hola Comostas!", "What is back propagation")
    check("Reply", len(replies) == 1)

    time.sleep(2)


    print("\t\tTest 2: Calling a tool\n\n")

    send("hi what does the weather look like today")
    check("Tool", len(weather_calls) > 0 and len(replies) == 2 and "rain" in replies[-1].lower())

    time.sleep(2)


    print("\t\tTest 3: Remembering the conversation\n\n")

    send("What was the first topic I asked you to explain?")
    check("Memory", len(replies) == 3 and "propagation" in replies[-1].lower())

    time.sleep(2)


    print("\t\tTest 4: Asking the user a question\n\n")

    send("Ask me what my favorite programming language is, then tell me one fact about it.")
    check("Ask user", len(questions) == 1 and len(replies) == 4 and "python" in replies[-1].lower())


    print("\t\tTest 5: Empty queue\n\n")

    agentic_loop(agent, mq, ws)
    check("Empty queue", len(replies) == 4)


    print("\t\tTest 6: Conversation expires\n\n")

    old_id = cm.conversation_id
    print(f"Sleeping for {sec + 2} seconds...")
    time.sleep(sec + 2)
    print("Done\n")

    send("hello again")
    check("Expired conversation", len(replies) == 5 and cm.conversation_id != old_id)



    print("\t\tResults\n\n")

    for name, passed in results.items():
        print(f"{'PASSED' if passed else 'FAILED'}: {name}")

    if cm.timer is not None:
        cm.timer.cancel()







