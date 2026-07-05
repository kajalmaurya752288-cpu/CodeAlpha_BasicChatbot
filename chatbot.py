def chatbot():
    print("=" * 50)
    print("🤖 Welcome to the CodeAlpha Basic Chatbot")
    print("=" * 50)
    print("Type 'bye' to exit the chatbot.\n")

    while True:
        user = input("You: ").strip().lower()

        if user == "hello":
            print("Bot: Hello! Nice to meet you. 😊")

        elif user == "hi":
            print("Bot: Hi! How can I help you today?")

        elif user == "how are you":
            print("Bot: I'm doing great! Thanks for asking.")

        elif user == "what is your name":
            print("Bot: I am a Basic Chatbot developed in Python.")

        elif user == "who made you":
            print("Bot: Kajal Maurya created me for the CodeAlpha Internship.")

        elif user == "python":
            print("Bot: Python is a popular programming language.")

        elif user == "help":
            print("Bot: You can ask me things like:")
            print("     hello")
            print("     hi")
            print("     how are you")
            print("     what is your name")
            print("     who made you")
            print("     python")
            print("     bye")

        elif user == "bye":
            print("Bot: Goodbye! Have a nice day. 👋")
            break

        else:
            print("Bot: Sorry, I don't understand that. Type 'help' to see available commands.")

chatbot()