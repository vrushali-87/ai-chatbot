 🤖RULED-BASED AI CHATBOT

A simple desktop chatbot built with Python's Tkinter, featuring a real chat-app style UI with message bubbles, avatars, and timestamps.
The bot replies using predefined rules (keyword matching) — no external AI/ML model involved.

 ✨ Features

- Chat-app style UI with rounded message bubbles (blue for user, green for bot)
- Avatar emojis (🧑 user / 🤖 bot) next to each message
- Per-message timestamps
- Scrollable chat history (mouse-wheel supported)
- Rule-based replies for common inputs: greetings, time, date, name, thanks, goodbye
- Auto-close on `bye` / `exit` / `quit`
- Send messages via button click or `Enter` key

## 🛠️ Tech Stack

- **Python 3**
- **Tkinter** — built-in GUI library (no extra install needed)
- **datetime** — for live time/date replies and message timestamps


## 🚀 Usage

1. Run `chatbot.py`
2. Type a message in the input box and hit **Send** (or press `Enter`)
3. Try these sample inputs:

   | You type | Bot replies |
   |----------|-------------|
   | `hi` / `hello` / `hey` | Hello! How can I help you? |
   | `how are you` | I am doing great. Thanks for asking! |
   | `what is your name` | I am a Rule-Based AI Chatbot. |
   | `time` | Current time |
   | `date` | Current date |
   | `bye` / `exit` / `quit` | Goodbye message, then app closes |
   | anything else | Sorry, I don't understand that. |

## 📁 Project Structure

```
rule-based-ai-chatbot/
│
├── chatbot.py      # Main application (GUI + chat logic)
└── README.md
```

## 🧠 How It Works

The bot doesn't use any AI/NLP model — it's purely **rule-based**:

1. User input is lowercased and stripped of extra spaces
2. It's compared against a fixed set of `if / elif` keyword checks
3. The matching rule's response is shown as a chat bubble
4. If nothing matches, a default fallback reply is shown

This makes it a great starting project for understanding GUI event handling and basic conditional logic before moving to NLP-based chatbots.



## 🗺️ Future Improvements
- [ ] Add more intents (weather via API, jokes, small talk)
- [ ] Make replies case/typo tolerant (basic NLP preprocessing)
- [ ] Save chat history to a file
- [ ] Add a "Clear Chat" button
- [ ] Package as a standalone `.exe` using PyInstaller

## 🙋 Author

Made with ❤️ as a learning project to practice Python GUI development.
