def chatbot():
    print("Welcome to Python Chatbot!")
    print("Type 'bye' to exit.")

    while True:
        user = input("You: ").lower()

        if user == "hello" or user == "hi":
            print("Bot: Hi! How are you?")

        elif user == "good morning":
            print("Bot: Good morning! Have a nice day.")

        elif user == "good afternoon":
            print("Bot: Good afternoon! How is your day going?")

        elif user == "good evening":
            print("Bot: Good evening! How are you?")

        elif user == "how are you":
            print("Bot: I am fine. Thank you!")

        elif user == "what is your name":
            print("Bot: I am Python Chatbot.")

        elif user == "thank you":
            print("Bot: You're welcome!")

        elif user == "what can you do":
            print("Bot: I can answer simple questions.")

        elif user == "who created you":
            print("Bot: I was created using Python.")

        elif user == "bye":
            print("Bot: Goodbye! Have a nice day.")
            break

        else:
            print("Bot: Sorry, I don't understand.")


chatbot()
