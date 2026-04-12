import tkinter as tk
from datetime import datetime
import speech_recognition as sr
import pyttsx3

# Voice engine
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

# Chatbot logic
def get_response(user_input):
    user_input = user_input.lower()

    if any(word in user_input for word in ["hello", "hi", "hey"]):
        return "Hello! How can I help you?"
    elif "name" in user_input:
        return "I am Fazil's Voice Chatbot 🤖"
    elif "time" in user_input:
        return datetime.now().strftime("%H:%M:%S")
    elif "how are you" in user_input:
        return "I'm doing great 😄"
    elif "bye" in user_input:
        return "Goodbye 👋"
    else:
        return "Sorry, I don't understand."

# Voice input
def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        display_message("Listening...", "bot")
        audio = r.listen(source)

    try:
        text = r.recognize_google(audio)
        display_message(text, "user")

        response = get_response(text)
        display_message(response, "bot")
        speak(response)

    except:
        display_message("Could not understand", "bot")

# Display message
def display_message(msg, sender):
    frame = tk.Frame(chat_frame, bg="#1e1e1e")

    if sender == "user":
        label = tk.Label(frame, text=msg, bg="#0084ff", fg="white",
                         padx=10, pady=5, wraplength=250)
        label.pack(anchor="e", padx=10, pady=2)
    else:
        label = tk.Label(frame, text=msg, bg="#2ecc71", fg="white",
                         padx=10, pady=5, wraplength=250)
        label.pack(anchor="w", padx=10, pady=2)

    frame.pack(fill="both")
    canvas.update_idletasks()
    canvas.yview_moveto(1.0)

# Send message
def send_message(event=None):
    msg = entry.get().strip()
    if msg == "":
        return

    display_message(msg, "user")
    response = get_response(msg)
    display_message(response, "bot")
    speak(response)

    entry.delete(0, tk.END)

# GUI
root = tk.Tk()
root.title("Voice Chatbot 🤖")
root.geometry("400x550")
root.configure(bg="#1e1e1e")

# Chat area
top_frame = tk.Frame(root)
top_frame.pack(fill="both", expand=True)

canvas = tk.Canvas(top_frame, bg="#1e1e1e", highlightthickness=0)
scrollbar = tk.Scrollbar(top_frame, command=canvas.yview)

chat_frame = tk.Frame(canvas, bg="#1e1e1e")

chat_frame.bind("<Configure>",
    lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
)

canvas.create_window((0, 0), window=chat_frame, anchor="nw", width=380)
canvas.configure(yscrollcommand=scrollbar.set)

canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

# Bottom
bottom_frame = tk.Frame(root, bg="#2c2c2c")
bottom_frame.pack(fill="x")

entry = tk.Entry(bottom_frame, font=("Arial", 12))
entry.pack(side="left", fill="x", expand=True, padx=5, pady=10)

entry.bind("<Return>", send_message)

send_btn = tk.Button(bottom_frame, text="Send", command=send_message,
                     bg="#0084ff", fg="white")
send_btn.pack(side="left", padx=5)

voice_btn = tk.Button(bottom_frame, text="🎤", command=listen,
                      bg="green", fg="white")
voice_btn.pack(side="right", padx=5)

# Welcome
display_message("Hi! I am your Voice Chatbot 🤖", "bot")
speak("Hello, I am your voice chatbot")

root.mainloop()
