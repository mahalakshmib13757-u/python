def chatbot():
    while True:
        try:
            user = input("You: ").lower()

            if user == "hi" or user == "hello":
                print("Bot: Hello!")

            elif user == "how are you":
                print("Bot: I am fine!")

            elif user == "what is your name":
                print("Bot: My name is ChatBot.")

            elif user == "what is python":
                print("Bot: Python is a programming language.")

            elif user == "who created you":
                print("Bot: I was created using Python.")

            elif user == "bye":
                print("Bot: Goodbye!")
                break

            else:
                print("Bot: Sorry, I don't understand.")

        except:
            print("Bot: Please enter valid input.")

chatbot()