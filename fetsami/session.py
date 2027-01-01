import time
from threading import Thread

from fetsami.loop import agentic_loop
from fetsami.message_queue import MessageQueue



class Session:

    def __init__(self, agent, send, max_messages = 5):
        self.agent = agent
        self.send = send
        self.queue = MessageQueue(max_messages)
        self.running = False
        self.thread = Thread(target=self.run, daemon=True)

    def start(self):
        self.running = True
        self.thread.start()

    def add_message(self, message):
        self.queue.add_message(message)

    def stop(self):
        self.running = False

    def run(self):
        while self.running:
            if self.queue.empty():
                time.sleep(0.1)
                continue

            try:
                agentic_loop(self.agent, self.queue, self.send)
            except Exception as e:
                self.send("Something went wrong. Please try again.")




