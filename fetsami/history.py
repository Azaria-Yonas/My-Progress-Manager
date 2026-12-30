from sqlalchemy import (
    create_engine, 
    DateTime,
    String, 
    Uuid ,
    func, 
)
from sqlalchemy.orm import (
    declarative_base,     
    mapped_column,
    Mapped, 
    Session, 
)
from fetsami.conversation import Conversation
from sqlalchemy.dialects.sqlite import DATETIME, JSON
from uuid import uuid4, UUID
from datetime import datetime
from pathlib import Path
from sqlite3 import connect




DB_PATH = Path(__file__).resolve().parent / "history.db"
ENGINE = create_engine(f"sqlite:///{DB_PATH}")
BASE = declarative_base()


def create_database(): 
    if not DB_PATH.is_file():
        connect(DB_PATH)

def initialize_db():
    BASE.metadata.create_all(ENGINE)







class ChatHistory(BASE):
    """This function records the visisble chat history between 
    the user and the agent"""

    __tablename__ = "chat_history"

    message_id : Mapped[UUID] =  mapped_column(Uuid, primary_key=True, default=uuid4)    
    conversation_id: Mapped[UUID] = mapped_column(Uuid, nullable=False)
    user_id: Mapped[UUID] = mapped_column(Uuid, nullable=False)


    role: Mapped[str] = mapped_column(String)   
    message : Mapped[str] = mapped_column(String)
    created_at : Mapped[datetime] = mapped_column(DATETIME(timezone = True), server_default=func.now(), index=True)



class AgentHistory(BASE):
    """This function records all the behind the scene outputs from all the 
    requests that are going to the LLM"""

    __tablename__ = "agent_history"

    output_id : Mapped[UUID] =  mapped_column(Uuid, primary_key=True, default=uuid4)    
    conversation_id: Mapped[UUID] = mapped_column(Uuid, nullable=False)
    user_id: Mapped[UUID] = mapped_column(Uuid, nullable=False)


    output: Mapped[dict] = mapped_column(JSON)    
    output_type: Mapped[str] = mapped_column(String)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now(), index=True)









class ChatHistoryManager:
    chat_history = ChatHistory
    def __init__ (self, user_id, conversation: Conversation):
        self.user_id = user_id
        self.conversation_manager = conversation
        self.previous_id = None

    def get_id(self):
        if self.previous_id is None:
            self.previous_id = self.conversation_manager.get_id()
        else:
            if not (self.previous_id == self.conversation_manager.get_id()):
                self.previous_id = self.conversation_manager.get_id()
        return self.conversation_manager.get_id()        

    def append(self, role, message):
        with Session(ENGINE) as session:
            conversation_id = self.get_id()
            
            chat = self.chat_history(conversation_id = conversation_id, user_id = self.user_id, role= role, message= message)

            session.add(chat)
            session.commit()

    def get_history(self):
        with Session(ENGINE) as session:
            conversation_id = self.get_id()

            rows = (
                session.query(self.chat_history)
                .filter_by(conversation_id=conversation_id, user_id=self.user_id)
                .order_by(self.chat_history.created_at)
                .all()
            )

            return [f"{row.role}: {row.message}" for row in rows]
            

        
class AgentHistoryManager:
    agent_history = AgentHistory

    def __init__ (self, user_id, conversation: Conversation):
        self.user_id = user_id
        self.conversation_manager = conversation
        self.previous_id = None

    def get_id(self):
        if self.previous_id is None:
            self.previous_id = self.conversation_manager.get_id()
        else:
            if not (self.previous_id == self.conversation_manager.get_id()):
                self.previous_id = self.conversation_manager.get_id()
        return self.conversation_manager.get_id()


    def append(self, output, output_type):
        with Session(ENGINE) as session:
            conversation_id = self.get_id()
            new_row = self.agent_history(conversation_id = conversation_id, user_id = self.user_id, output= output, output_type = output_type)
            session.add(new_row)
            session.commit() 

    def get_history(self):
        with Session(ENGINE) as session:
            conversation_id = self.get_id()

            rows = (
                session.query(self.agent_history)
                .filter_by(conversation_id=conversation_id, user_id=self.user_id)
                .order_by(self.agent_history.created_at)
                .all()
            )

            return [row.output for row in rows]
    






if __name__ == "__main__":
    import time
    import sqlite3

    def test():
        initialize_db()
        id = uuid4()

        conversation = Conversation(10)
        chat = ChatHistoryManager(id, conversation)
        agent = AgentHistoryManager(id, conversation)



        print("\t\tTest 1\n\n")
    

        chat.append(role="user", message="hi what does the weather look like today")
        agent.append({"output_text":"It is looking like the weather is..."}, "response")
        chat.append(role= "agent", message= "It is looking like the weather is...")
        chat.append(role="user", message="should I bring an umbrella or would a coat suffice?")
        agent.append({"output_text": "A coat will suffice"}, "response")
        chat.append(role = "agent", message="A coat will suffice")


        print(chat.get_history())


        print("\t\tTest 2\n\n")


        chat.append(role = "user", message="can you create a task for me... ")
        agent.append({"functon call":[]}, "reasoning")
        agent.append({"output_text": "Task created"}, "response")
        chat.append(role = "agent", message="Task created successfully")


        print("\n\n\n\nSleeping for 12 seconds...")
        time.sleep(12)
        print("Done\n\n\n")


        chat.append(role="user", message="hi what does the weather look like today")
        agent.append({"output_text":"It is looking like the weather is..."}, "response")
        chat.append(role= "agent", message= "It is looking like the weather is...")
        chat.append(role="user", message="should I bring an umbrella or would a coat suffice?")
        agent.append({"output_text": "A coat will suffice"}, "response")
        chat.append(role = "agent", message="A coat will suffice")

        print(chat.get_history())

    def peep_conversation():
        conn = sqlite3.connect(DB_PATH)
        curr = conn.cursor()

        rows = curr.execute("SELECT role, message, created_at FROM chat_history ORDER BY created_at DESC LIMIT 10").fetchall()

        conn.close()

        for role, message, created_at in reversed(rows):
            print(f"[{created_at}] {role}: {message}")

    def peep_reasoning():
        conn = sqlite3.connect(DB_PATH)
        curr = conn.cursor()

        rows = curr.execute("SELECT output_type, output, created_at FROM agent_history ORDER BY created_at DESC LIMIT 10").fetchall()

        conn.close()

        for output_type, output, created_at in reversed(rows):
            print(f"[{created_at}] {output_type}: {output}")   

    peep_conversation()
    peep_reasoning()

















