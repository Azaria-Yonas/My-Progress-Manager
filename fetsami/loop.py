from fetsami.create_agent import create_agent








MAX_IT = 10




def agentic_loop (agent, message_queue, ws):

    mq = message_queue


    for I in range(MAX_IT):
        for message in mq.get_message():
            agent.memory.chat_history.append("user", message)


        agent_response = agent.ask(str(mq.get_message()))


        if mq.get_message() is None:
            print(agent_response)




if __name__ == "__main__":
    uuid = 1234567
    from fetsami.conversation import Conversation
    from fetsami.message_queue import MessageQueue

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
                "api_key": ""            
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
    




  
    







        


    




    













if __name__ == "__main__":
    ...











