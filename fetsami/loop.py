from fetsami.create_agent import create_agent








MAX_IT = 1




def agentic_loop (agent, message_queue, ws):

    mq = message_queue

    for I in range(MAX_IT):
        messages = mq.get_messages()

        if not messages:
            break

        for message in messages:
            agent.memory.chat_history.append("user", str(message))

        agent_response = agent.ask(str(messages), spit_output = True)

        agent.memory.agent_history.append(agent_response, "response")

        ws(agent_response)



if __name__ == "__main__":
    from uuid import uuid4
    from fetsami.conversation import Conversation
    from fetsami.message_queue import MessageQueue
    from fetsami.history import initialize_db
    from dotenv import load_dotenv
    import os

    load_dotenv("fetsami/.env")

    KEY = os.getenv("CHAT_GPT_API_KEY")

    initialize_db()

    uuid = uuid4()

    cm = Conversation()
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

    mq.add_message("Hola Comostas!")
    mq.add_message("What is back propagation")


    agent = create_agent(uuid, cm, config)

    def ws(message):
        print(f'Agent: {message}')

    agentic_loop(agent, mq, ws)
    



