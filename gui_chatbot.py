import re
import json
import tkinter as tk
from tkinter.scrolledtext import ScrolledText

# Load rules from JSON
with open("rules.json", "r") as file:
    rules_data = json.load(file)

rules = [(item["pattern"], item["response"]) for item in rules_data]


def get_response(user):
    user = user.lower()

    if user == "bye":
        return "Goodbye! Have a nice day.", True

    for pattern, response in rules:
        if re.search(pattern, user):
            return re.sub(pattern, response, user), False

    return "I don't understand. Can you rephrase?", False


def send_message(event=None):
    user = entry.get().strip()
    if not user:
        return

    chat_area.insert(tk.END, "You: " + user + "\n")

    response, exit_flag = get_response(user)
    chat_area.insert(tk.END, "Bot: " + response + "\n\n")

    entry.delete(0, tk.END)
    chat_area.yview(tk.END)

    if exit_flag:
        window.after(800, window.destroy)


# -------- GUI --------
window = tk.Tk()
window.title("Rule-Based Chatbot")
window.geometry("400x500")

chat_area = ScrolledText(window, wrap=tk.WORD, font=("Arial", 12))
chat_area.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

# Bottom frame to hold entry + button
bottom_frame = tk.Frame(window)
bottom_frame.pack(fill=tk.X, padx=10, pady=5)

entry = tk.Entry(bottom_frame, font=("Arial", 12))
entry.pack(side=tk.LEFT, fill=tk.X, expand=True)

send_btn = tk.Button(bottom_frame, text="Send", command=send_message)
send_btn.pack(side=tk.RIGHT, padx=5)

# Press Enter to send
entry.bind("<Return>", send_message)

window.mainloop()
