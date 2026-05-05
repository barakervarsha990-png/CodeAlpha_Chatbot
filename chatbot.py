import tkinter as tk
from tkinter import scrolledtext
import random
import datetime

# --- Chatbot Logic ---
def get_time():
    return datetime.datetime.now().strftime("%H:%M:%S")

def chatbot_response(user_input):
    user_input = user_input.lower()

    if user_input in ["hello", "hi", "hey"]:
        return random.choice(["Hi there!", "Hello!", "Hey! 👋"])

    elif "how are you" in user_input:
        return "I'm doing great! 😊"

    elif "time" in user_input:
        return f"Current time is {get_time()}"

    elif user_input in ["bye", "exit", "quit"]:
        return "Goodbye! 👋"

    else:
        return "Sorry, I don't understand."

# --- Send Message Function ---
def send_message(event=None):   # ✅ event added for Enter key
    user_input = entry_box.get().strip()

    if user_input == "":
        return

    # Show user message
    chat_area.insert(tk.END, "You: " + user_input + "\n", "user")

    # Get bot response
    response = chatbot_response(user_input)

    # Show bot response
    chat_area.insert(tk.END, "Bot: " + response + "\n\n", "bot")

    # Clear input box
    entry_box.delete(0, tk.END)

    # Auto scroll
    chat_area.yview(tk.END)

    # Close app if user says bye
    if user_input.lower() in ["bye", "exit", "quit"]:
        window.after(1000, window.destroy)

# --- Clear Chat ---
def clear_chat():
    chat_area.delete("1.0", tk.END)

# --- Main Window ---
window = tk.Tk()
window.title("Modern Chatbot")
window.geometry("420x520")
window.configure(bg="#1e1e1e")

# --- Chat Area ---
chat_area = scrolledtext.ScrolledText(
    window,
    wrap=tk.WORD,
    font=("Segoe UI", 12),
    bg="#2b2b2b",
    fg="white",
    insertbackground="white"
)
chat_area.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

# Text colors
chat_area.tag_config("user", foreground="#4fc3f7")  # blue
chat_area.tag_config("bot", foreground="#81c784")   # green

# --- Entry Box ---
entry_box = tk.Entry(
    window,
    font=("Segoe UI", 13),
    bg="#3c3f41",
    fg="white",
    insertbackground="white"
)
entry_box.pack(padx=10, pady=5, fill=tk.X)

# ✅ ENTER KEY WORKS HERE
entry_box.bind("<Return>", send_message)

# --- Buttons ---
button_frame = tk.Frame(window, bg="#1e1e1e")
button_frame.pack(pady=8)

send_button = tk.Button(
    button_frame,
    text="Send",
    width=10,
    bg="#4caf50",
    fg="white",
    font=("Segoe UI", 10, "bold"),
    command=send_message   # ✅ correctly linked
)
send_button.grid(row=0, column=0, padx=6)

clear_button = tk.Button(
    button_frame,
    text="Clear",
    width=10,
    bg="#f44336",
    fg="white",
    font=("Segoe UI", 10, "bold"),
    command=clear_chat
)
clear_button.grid(row=0, column=1, padx=6)

# --- Run App ---
window.mainloop()