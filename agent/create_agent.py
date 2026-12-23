from bootstrap.bootstrap import Bootstrap
from model.model import create_model
from agent.agent import Agent
from history import AgentHistoryManager, ChatHistoryManager
from memory import Memory
from user import User
from model.model import create_model
from tool.tool import Tool




        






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






    