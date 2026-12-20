
from uuid import uuid4
from time import time
from datetime import datetime
import threading

class Conversation:
    """This function tracks the converstion. If a conversation has been idle for longer 
    than 5 minutes (the default) then the the conversation manager creates a new conversation.
    Therefore, the agent and the user need to be in continous communication for the conversation
    to persist. Moreover, Every time that the user or the agent sends a message the timer for the
    coversation to expire resets.

    The get_id() function is the only function exposed all the others are meant for internal use.

    """

   

    def __init__(self, seconds = 300):
        self.seconds = seconds
        self.conversation_id = None
        self.pconversation_id = None
        self.timer = None
        self.default_conversation = uuid4()
        self.lock = threading.Lock()
        self.history = {}

    def check(self):
        return (self.timer is None) == (self.conversation_id is None) 

    def set_timer (self, time = None):
        if time is None:
            time = self.seconds
        return threading.Timer(time, self.expire)



    def expire(self):
        """This is the funciton that executes when the user 
        fails to keep the conversation going and the agent has 
        no choice but to drop the old conversation and revert
        to the initial state."""
        with self.lock:
            self.pconversation_id = self.conversation_id
            self.conversation_id, self.timer = None, None




    def get_id(self):
        """This is the only function that is exposed"""
        with self.lock:
            if not self.check(): 
                self.pconversation_id = self.conversation_id
                self.conversation_id, self.timer = None, None

            if not isinstance(self.timer, threading.Timer):
                self.conversation_id, self.timer = uuid4(), self.set_timer()

                self.timer.start()

            
            else:
                if self.timer.is_alive():
                    self.timer.cancel()
                    self.timer = self.set_timer()
                    self.timer.start()
                else:
                    self.pconversation_id = self.conversation_id
                    self.conversation_id, self.timer = uuid4(), self.set_timer()
                    self.timer.start()

            self.history[str(datetime.now())] = self.conversation_id
                                    
            return self.conversation_id
                
            

        







if __name__ == "__main__":

    import time


    sec = 5    
    print(f"Conversation Manager initialized with {sec} second timer\n\n\n")
    conversation_manger = Conversation(sec)



    id = conversation_manger.get_id()    
    original_id = id
    print (f"Original ID: {original_id}")
    print(f"{sec} timer started.\n\n\n")



    print ("\t\tTest 1\n\n")
    print("1. Sleeping for 2 Seconds...")
    time.sleep(2)
    print("2. Done sleeping!")
    print("3. Fecthing Id (should be the SAME):")

    id = conversation_manger.get_id()

    print(f"4. \tOriginal Id: \t{original_id} \n\tPrinted ID: \t{id}\n")
    print("5. Comparison Results:")
    if original_id == id:
        print("\t2 second test passed!!!\n" * 3)
    else:
        print("\t2 second test failed!!!\n" * 3)
    print(f"6. Test 1 Complete. {sec} second timer reset.\n\n")





    print ("\t\tTest 2\n\n")
    print(f"1. Sleeping for {sec+1} seconds ({sec} timer should expire)...")
    time.sleep(sec+1)
    print("2. Done Sleeping!")
    print("3. Fecthing Id (should be DIFFERENT):")

    id = conversation_manger.get_id()

    print(f"4. \tOriginal Id: \t{original_id} \n\tPrinted ID: \t{id}\n")
    print("5. Comparison Results:")
    if original_id != id:
        print(f"\t{sec+1} second test passed!!!\n" * 3)
    else:
        print(f"\t{sec+1} second test failed!!!\n" * 3)
    print(f"6. Test 2 Complete.")














