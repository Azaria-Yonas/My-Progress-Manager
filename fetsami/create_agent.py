from fetsami.bootstrap.bootstrap import Bootstrap
from fetsami.model.model import create_model
from fetsami.agent import Agent
from fetsami.history import AgentHistoryManager, ChatHistoryManager
from fetsami.memory import Memory
from fetsami.user import User
from fetsami.model.model import create_model
from fetsami.tool.tool import Tool




        






def create_agent(user_id, conversation_manager, model_config):

    user_data = User(uuid=user_id)
    model = create_model(model_config)


    chat_history = ChatHistoryManager(user_data.user_id, conversation_manager)
    agent_history = AgentHistoryManager(user_data.user_id, conversation_manager)

    instructions = Bootstrap()

    tools = Tool()
    
    memory = Memory(agent_history=agent_history, chat_history=chat_history, bootstrap=instructions, user_data=user_data, tools=tools)
    


    agent = Agent(user= user_data, model= model, memory=memory, tool_registry=tools)


    return agent






    