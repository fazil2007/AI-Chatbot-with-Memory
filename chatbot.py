import tkinter as tk
from datetime import datetime

# Memory file
FILE_NAME = "chat_history.txt"

# Load past chat
def load_history():
    try:
        with open(FILE_NAME, "r") as f:
            return f.read()
    except:
        return ""

# Save chat
def save_history(text):
    with open(FILE_NAME, "a") as f:
        f.write(text + "\n")

# Chatbot logic
def get_response(user_input):
    user_input = user_input.lower()

    if "hello" in user_input:
        return "Hi! How can I help you?"
    elif "your name" in user_input:
        return "I am Fazil's Chatbot 🤖"
    elif "time" in user_input:
        return datetime.now().strftime("%H:%M:%S")
    elif "how are you" in user_input:
        return "I'm just code, but I'm doing great 😄"
    elif "bye" in user_input:
        return "Goodbye! See you soon 👋"
    else:
        return "I didn't understand that."

# Send message
def send_message():
    user_msg = entry.get()
    if user_msg == "":
        return

    chat.insert(tk.END, "You: " + user_msg + "\n")

    save_history("You: " + user_msg)

    response = get_response(user_msg)

    chat.insert(tk.END, "Bot: " + response + "\n\n")

    save_history("Bot: " + response)

    entry.delete(0, tk.END)

# GUI
root = tk.Tk()
root.title("AI Chatbot")
root.geometry("400x500")

chat = tk.Text(root)
chat.pack(pady=10)

# Load previous chat
chat.insert(tk.END, load_history())

entry = tk.Entry(root, width=30)
entry.pack(side=tk.LEFT, padx=10)

send_btn = tk.Button(root, text="Send", command=send_message)
send_btn.pack(side=tk.LEFT)

root.mainloop()
