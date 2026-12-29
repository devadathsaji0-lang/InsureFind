# run.py - Chatbot run cheyyan
from chatbot import get_reply

print("Chatbot started. Exit cheyyan exit type cheyyu.")
while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit"]:
        print("Bot: Bye")
        break
    print("Bot:", get_reply(user_input))
