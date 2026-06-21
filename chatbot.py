import tkinter as tk
from datetime import datetime

window = tk.Tk()
window.title("Rule-Based AI Chatbot")
window.geometry("500x600")
window.resizable(False, False)
window.configure(bg="#EEF1F8")

# ---- Header bar ----
header_frame = tk.Frame(window, bg="#3B82F6")
header_frame.pack(fill="x")

title_label = tk.Label(
    header_frame,
    text="🤖 Rule-Based AI Chatbot",
    font=("Segoe UI", 16, "bold"),
    bg="#3B82F6",
    fg="white",
    pady=14
)
title_label.pack()


chat_container = tk.Frame(window, bg="#EEF1F8")
chat_container.pack(padx=12, pady=12, fill="both", expand=True)

canvas = tk.Canvas(chat_container, bg="white", highlightthickness=0)
scrollbar = tk.Scrollbar(chat_container, orient="vertical", command=canvas.yview)
canvas.configure(yscrollcommand=scrollbar.set)

canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

inner_frame = tk.Frame(canvas, bg="white")
canvas_window = canvas.create_window((0, 0), window=inner_frame, anchor="nw")

def _resize_inner(event):
    canvas.itemconfig(canvas_window, width=event.width)

def _update_scrollregion(event):
    canvas.configure(scrollregion=canvas.bbox("all"))

canvas.bind("<Configure>", _resize_inner)
inner_frame.bind("<Configure>", _update_scrollregion)

def _on_mousewheel(event):
    canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

canvas.bind_all("<MouseWheel>", _on_mousewheel)


def add_message(sender, text, time_str):
    """Creates one real chat-bubble row (Label sized to its own text)."""
    row = tk.Frame(inner_frame, bg="white")
    row.pack(fill="x", pady=4, padx=10)

    if sender == "user":
        wrapper = tk.Frame(row, bg="white")
        wrapper.pack(anchor="e")

        bubble = tk.Label(
            wrapper, text=text, bg="#3B82F6", fg="white",
            font=("Segoe UI", 11, "bold"), wraplength=260,
            justify="left", padx=12, pady=8
        )
        bubble.pack(side="left")

        avatar = tk.Label(wrapper, text="🧑", bg="white", font=("Segoe UI", 14))
        avatar.pack(side="left", padx=(6, 0))

        time_label = tk.Label(row, text=time_str, bg="white",
                               fg="#9A9A9A", font=("Segoe UI", 8))
        time_label.pack(anchor="e", padx=(0, 4))

    else:
        wrapper = tk.Frame(row, bg="white")
        wrapper.pack(anchor="w")

        avatar = tk.Label(wrapper, text="🤖", bg="white", font=("Segoe UI", 14))
        avatar.pack(side="left", padx=(0, 6))

        bubble = tk.Label(
            wrapper, text=text, bg="#DFF5EA", fg="#0F4C3A",
            font=("Segoe UI", 11), wraplength=260,
            justify="left", padx=12, pady=8
        )
        bubble.pack(side="left")

        time_label = tk.Label(row, text=time_str, bg="white",
                               fg="#9A9A9A", font=("Segoe UI", 8))
        time_label.pack(anchor="w", padx=(4, 0))

    inner_frame.update_idletasks()
    canvas.configure(scrollregion=canvas.bbox("all"))
    canvas.yview_moveto(1.0)


# Initial welcome message
add_message("bot", "Welcome! I am your Rule-Based AI Chatbot.",
            datetime.now().strftime("%I:%M %p"))

# ---- Input frame ----
input_frame = tk.Frame(window, bg="#EEF1F8")
input_frame.pack(pady=(0, 12))


def send_message():
    original_message = user_input.get().strip()
    message = original_message.lower()

    if original_message == "":
        return

    now_str = datetime.now().strftime("%I:%M %p")

    # User ka message bubble
    add_message("user", original_message, now_str)

    # Rule-based chatbot logic (UNCHANGED)
    if message in ["hi", "hiii", "hello", "hey", "hey there", "hiiie"]:
        reply = "Hello! How can I help you?"

    elif message == "how are you":
        reply = "I am doing great. Thanks for asking!"

    elif message == "what is your name":
        reply = "I am a Rule-Based AI Chatbot. whats your name?"
    elif message in ["thanks", "thank you", "thnks"]:
        reply = "You're welcome! If you have any more questions, feel free to ask."
    
    elif message == "time":
        reply = datetime.now().strftime("%I:%M %p")

    elif message == "date":
        reply = datetime.now().strftime("%d-%m-%Y")

    elif message in ["bye", "exit", "quit"]:
        reply = "Goodbye! Have a great day!"
        window.after(1000, window.destroy)
        # 1 second ke baad window close karna
    else:
        reply = "Sorry, I don't understand that."

    # Bot ka response bubble
    add_message("bot", reply, now_str)

    # Input box clear karna
    user_input.delete(0, tk.END)


# ---- Input field ----
user_input = tk.Entry(
    input_frame,
    width=37,
    font=("Segoe UI", 12),
    bg="white",
    fg="black",
    relief="flat",
    highlightthickness=1,
    highlightbackground="#D1D5DB",
    highlightcolor="#3B82F6"
)
user_input.pack(side="left", ipady=6, padx=(0, 8))

user_input.bind("<Return>", lambda event: send_message())

# ---- Send button ----
send_button = tk.Button(
    input_frame,
    text="Send",
    command=send_message,
    bg="#22C55E",
    fg="white",
    font=("Segoe UI", 11, "bold"),
    relief="flat",
    padx=18,
    pady=8,
    cursor="hand2",
    activebackground="#16A34A",
    activeforeground="white"
)
send_button.pack(side="left")

send_button.bind("<Enter>", lambda e: send_button.config(bg="#16A34A"))
send_button.bind("<Leave>", lambda e: send_button.config(bg="#22C55E"))

window.mainloop()
