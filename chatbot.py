import tkinter as tk
from datetime import datetime
import re

def get_response(user_input):
    user_input = user_input.lower().strip()
    
    patterns = {
        r'\b(hello|hi|hey|howdy)\b': "Hi there! How can I help you today?",
        r'\b(how are you|how do you do|how\'s it going)\b': "I'm doing great! How about you?",
        r'\b(what is your name|who are you)\b': "I'm ChatBot, your virtual assistant!",
        r'\b(what time is it|current time)\b': f"The current time is {datetime.now().strftime('%H:%M:%S')}.",
        r'\b(what is today\'s date|what day is it|today\'s date)\b': f"Today is {datetime.now().strftime('%A, %B %d, %Y')}.",
        r'\b(help|assist|support)\b': "You can ask me about time, date, or just chat. Type 'bye' to exit.",
        r'\b(bye|goodbye|see you|exit|quit)\b': "GOODBYE",
    }
    
    for pattern, response in patterns.items():
        if re.search(pattern, user_input):
            return response
    return "I'm not sure I understand. Could you rephrase that? Type 'help' for options."

# ---------------- GUI Setup ----------------
def send_message():
    user_input = entry.get().strip()
    if not user_input:
        return
    chat_area.config(state="normal")
    chat_area.insert(tk.END, f"You: {user_input}\n")
    entry.delete(0, tk.END)
    
    response = get_response(user_input)
    if response == "GOODBYE":
        chat_area.insert(tk.END, "ChatBot: Goodbye! Have a great day! 👋\n")
        entry.config(state="disabled")
        send_btn.config(state="disabled")
    else:
        chat_area.insert(tk.END, f"ChatBot: {response}\n")
    chat_area.config(state="disabled")
    chat_area.yview(tk.END)

root = tk.Tk()
root.title("ChatBot GUI")
root.geometry("500x500")

# Chat display
chat_area = tk.Text(root, state="disabled", wrap="word")
chat_area.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

# Entry box
entry_frame = tk.Frame(root)
entry_frame.pack(padx=10, pady=10, fill=tk.X)

entry = tk.Entry(entry_frame, font=("Arial", 14))
entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
entry.bind("<Return>", lambda event: send_message())

send_btn = tk.Button(entry_frame, text="Send", command=send_message)
send_btn.pack(side=tk.LEFT, padx=5)

# Welcome message
chat_area.config(state="normal")
chat_area.insert(tk.END, "ChatBot: Welcome! Type 'help' for options or 'bye' to exit.\n")
chat_area.config(state="disabled")

root.mainloop()