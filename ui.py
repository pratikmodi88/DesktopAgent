import tkinter as tk
import threading
import time

from core.brain import Brain
from voice_input import listen
from voice_output import speak
from wake_word import WakeWordListener


class ChatAssistantUI:

    def __init__(self):
        self.brain = Brain()
        self.is_busy = False

        # ================= WINDOW =================
        self.root = tk.Tk()
        self.root.title("Assistant")
        self.root.geometry("420x600+900+200")
        self.root.configure(bg="#121212")
        self.root.overrideredirect(True)
        self.root.attributes("-topmost", True)

        # ================= DRAG =================
        self.root.bind("<Button-1>", self.start_move)
        self.root.bind("<B1-Motion>", self.do_move)

        # ================= CHAT AREA =================
        self.chat_frame = tk.Frame(self.root, bg="#121212")
        self.chat_frame.pack(fill="both", expand=True)

        self.canvas = tk.Canvas(
            self.chat_frame,
            bg="#121212",
            highlightthickness=0
        )
        self.scrollbar = tk.Scrollbar(
            self.chat_frame,
            orient="vertical",
            command=self.canvas.yview
        )

        self.scrollable_frame = tk.Frame(self.canvas, bg="#121212")

        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )

        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=self.scrollbar.set)

        self.canvas.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")

        # ================= INPUT BAR =================
        self.input_frame = tk.Frame(self.root, bg="#1a1a1a")
        self.input_frame.pack(fill="x")

        self.mic_button = tk.Button(
            self.input_frame,
            text="🎤",
            bg="#333",
            fg="white",
            command=self.start_voice,
            relief="flat",
            width=5
        )
        self.mic_button.pack(side="right", padx=5, pady=5)

        self.status = tk.Label(
            self.input_frame,
            text="Idle",
            bg="#1a1a1a",
            fg="white"
        )
        self.status.pack(side="left", padx=10)

        # 🧠 Wake word
        self.wake_listener = WakeWordListener(self.start_voice)
        self.wake_listener.start()

    # ==============================
    # 💬 ADD CHAT BUBBLE
    # ==============================
    def add_message(self, text, role="assistant"):
        frame = tk.Frame(
            self.scrollable_frame,
            bg="#121212"
        )
        frame.pack(fill="both", pady=5)

        if role == "user":
            bubble_color = "#2b6cb0"
            anchor = "e"
        else:
            bubble_color = "#2d2d2d"
            anchor = "w"

        label = tk.Label(
            frame,
            text=text,
            bg=bubble_color,
            fg="white",
            wraplength=300,
            justify="left",
            padx=10,
            pady=6
        )

        label.pack(anchor=anchor, padx=10)

        self.canvas.update_idletasks()
        self.canvas.yview_moveto(1)

    # ==============================
    # 🎤 VOICE ENTRY POINT
    # ==============================
    def start_voice(self):
        if self.is_busy:
            return

        self.is_busy = True
        threading.Thread(target=self.voice_flow, daemon=True).start()

    # ==============================
    # 🎧 MAIN FLOW
    # ==============================
    def voice_flow(self):
        try:
            self.set_status("Listening...")

            user_input = listen()

            if not user_input:
                self.set_status("Idle")
                self.is_busy = False
                return

            self.add_message(user_input, "user")

            self.set_status("Thinking...")

            response = self.brain.process(user_input)

            self.add_message(response, "assistant")

            self.set_status("Speaking...")

            speak(response)

        except Exception as e:
            print("Error:", e)

        finally:
            self.set_status("Idle")
            self.is_busy = False

    # ==============================
    # 💬 STATUS
    # ==============================
    def set_status(self, text):
        self.status.config(text=text)

    # ==============================
    # 🖱️ DRAG
    # ==============================
    def start_move(self, event):
        self.x = event.x
        self.y = event.y

    def do_move(self, event):
        x = event.x_root - self.x
        y = event.y_root - self.y
        self.root.geometry(f"+{x}+{y}")

    # ==============================
    # 🚀 RUN
    # ==============================
    def run(self):
        self.add_message("Hi, I'm your assistant 👋")
        self.root.mainloop()


if __name__ == "__main__":
    app = ChatAssistantUI()
    app.run()