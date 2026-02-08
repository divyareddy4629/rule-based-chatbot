import re
import json

# Load rules from JSON file
with open("rules.json", "r") as file:
    rules_data = json.load(file)

# Convert JSON into usable rule list
rules = [(item["pattern"], item["response"]) for item in rules_data]


def chatbot():
    print("Chatbot started. Type 'bye' to exit.\n")

    while True:
        user = input("You: ").lower()

        # Exit condition
        if user == "bye":
            print("Bot: Goodbye! Have a nice day.")
            break

        # Rule matching
        for pattern, response in rules:
            if re.search(pattern, user):
                print("Bot:", re.sub(pattern, response, user))
                break
        else:
            print("Bot: I don't understand. Can you rephrase?")


chatbot()
