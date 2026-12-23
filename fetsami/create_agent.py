from fetsami.bootstrap.bootstrap import Bootstrap
from fetsami.model.model import create_model
from fetsami.agent import Agent
from fetsami.history import AgentHistoryManager, ChatHistoryManager
from fetsami.memory import Memory
from fetsami.model.model import create_model
from fetsami.tool.tool import Tool




        






def create_agent(user_id, conversation_manager, model_config): 
    model = create_model(model_config)


    chat_history = ChatHistoryManager(user_id, conversation_manager)
    agent_history = AgentHistoryManager(user_id, conversation_manager)

    instructions = Bootstrap()

    tools = Tool()
    
    memory = Memory(agent_history=agent_history, chat_history=chat_history, bootstrap=instructions, tools=tools)
    


    agent = Agent(user_id, model= model, memory=memory, tool_registry=tools)


    return agent






    