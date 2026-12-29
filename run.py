# run.py - Chatbot run cheyyan
from chatbot import get_chatbot_reply

print("InsureFind Chatbot started. Exit cheyyan 'exit' type cheyyu.")
print("-------------------------------------------")

while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit", "bye"]:
        print("Bot: Bye. Nanni.")
        break
    reply = get_chatbot_reply(user_input)
    print("Bot:", reply)
    print("-------------------------------------------")
