
def chatbot():

    print("Chatbot: Hello! I am your Python chatbot.")
    print("Chatbot: Type 'bye' to exit.")

    while True:

        user_input = input("You: ").lower()

        if user_input == "hello":
            print("Bot: Hi! How are you?")

        elif user_input == "how are you":
            print("Bot: I am fine, thanks!")

        elif user_input == "what is your name":
            print("Bot: My name is Python Bot.")

        elif user_input == "bye":
            print("Bot: Goodbye!")
            break

        else:
            print("Bot: Sorry, I don't understand.")

chatbot()
