# Enhanced Rule-Based Chatbot using if-else

print("="*40)
print(" 🤖 WELCOME TO PYBOT CHATBOT ")
print("="*40)
print("Type 'bye' to exit at any time.\n")

while True:
    user = input("You: ").lower()

    if user in ["hi", "hello", "hey"]:
        print("PyBot: Hello! Nice to meet you.")

    elif user in ["how are you", "how are you doing"]:
        print("PyBot: I'm doing great! How about you?")

    elif user in ["i am fine", "good", "i am good"]:
        print("PyBot: Glad to hear that! 😊")

    elif user == "what is your name":
        print("PyBot: My name is PyBot, your virtual assistant.")

    elif user == "who created you":
        print("PyBot: I was created using Python and if-else logic.")

    elif user == "what can you do":
        print("PyBot: I can chat, answer basic questions, and keep you company!")

    elif user == "tell me a joke":
        print("PyBot: Why do programmers prefer dark mode? Because light attracts bugs! 😂")

    elif user == "time":
        from datetime import datetime
        current_time = datetime.now().strftime("%H:%M:%S")
        print("PyBot: Current time is", current_time)

    elif user == "date":
        from datetime import datetime
        current_date = datetime.now().strftime("%d-%m-%Y")
        print("PyBot: Today's date is", current_date)

    elif user == "help":
        print("PyBot: You can try:")
        print("- hi / hello")
        print("- what is your name")
        print("- what can you do")
        print("- tell me a joke")
        print("- time / date")
        print("- bye")

    elif user == "bye":
        print("PyBot: Goodbye! Have a wonderful day 👋")
        break

    elif user == "thanks":
        print("PyBot: You're welcome! 😊")

    else:
        print("PyBot: Sorry, I don't understand that yet.")
