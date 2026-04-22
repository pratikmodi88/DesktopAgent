from core.brain import Brain
from voice_input import listen
from voice_output import speak

def main():
    brain = Brain()

    print("🧠 Desktop Assistant Started")
    print("Say 'exit' to quit\n")

    while True:
        user_input = listen()

        if not user_input:
            continue

        print(f"You: {user_input}")

        if user_input.lower() == "exit":
            speak("Goodbye!")
            break

        try:
            response = brain.process(user_input)
        except Exception as e:
            print("❌ Error:", e)
            response = "Something went wrong"

        speak(response)


if __name__ == "__main__":
    main()