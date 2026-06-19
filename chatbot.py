def get_response(user_input):
    """Return a predefined reply based on user input."""
    user_input = user_input.lower().strip()

    if user_input in ["hello", "hi", "hey"]:
        return "Hi there! 👋"
    elif user_input in ["how are you", "how are you?", "how r u"]:
        return "I'm fine, thanks! How about you? 😊"
    elif user_input in ["what's your name", "what is your name", "who are you"]:
        return "I'm ChatBot, your simple rule-based assistant!"
    elif user_input in ["what can you do", "help", "commands"]:
        return ("I can respond to: 'hello', 'how are you', "
                "'what's your name', 'what time is it', 'bye', and more!")
    elif user_input in ["bye", "goodbye", "see you", "exit", "quit"]:
        return "Goodbye! Have a great day! 👋"
    else:
        return "Sorry, I didn't understand that. Type 'help' to see what I can respond to."


def chat():
    """Main chat loop."""
    print("=" * 40)
    print("       Welcome to ChatBot! 🤖")
    print("  Type 'bye' or 'quit' to exit.")
    print("=" * 40)

    while True:
        user_input = input("\nYou: ").strip()

        if not user_input:
            print("Bot: Please say something!")
            continue

        response = get_response(user_input)
        print(f"Bot: {response}")

        # Exit the loop if user says goodbye
        if user_input.lower() in ["bye", "goodbye", "see you", "exit", "quit"]:
            break


if __name__ == "__main__":
    chat()
