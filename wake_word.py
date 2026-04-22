import threading
from voice_input import listen

class WakeWordListener:

    def __init__(self, callback):
        self.callback = callback
        self.running = True

        self.wake_words = [
            "hey assistant",
            "ok assistant",
            "okay assistant"
        ]

    def start(self):
        thread = threading.Thread(target=self.listen_loop, daemon=True)
        thread.start()

    def listen_loop(self):
        print("🟢 Wake word listening started...")

        while self.running:
            text = listen()

            if not text:
                continue

            text = text.lower()
            print("Heard:", text)

            if any(w in text for w in self.wake_words):
                print("🔥 Wake word detected!")
                self.callback()