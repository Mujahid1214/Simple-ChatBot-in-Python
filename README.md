# 🤖 Simple Q&A Chatbot in Python

A lightweight, beginner-friendly chatbot built in Python that reads questions and answers from a plain `.txt` file and responds to user input in the terminal — no internet, no APIs, no external libraries required.

---

## 📸 Preview

```
========================================
   Welcome to Mujahid's Q&A Chatbot!
   Type 'quit' to exit.
========================================

You: what is your name?
Bot: My name is Mujahid.

You: what is python?
Bot: Python is a popular programming language known for being easy to read and write.

You: quit
Bot: Goodbye! See you next time.
```

---

## 📁 Project Structure

```
📦 qa-chatbot/
├── chatbot.py       # Main Python script (the bot logic)
└── qa_data.txt      # Your questions and answers database
```

---

## ⚙️ How It Works

1. The bot **reads** `qa_data.txt` on startup and loads all Q&A pairs into memory.
2. You **type a question** in the terminal.
3. The bot looks for an **exact or partial match** in its loaded data.
4. It **prints the answer** — or a polite "I don't know" if no match is found.
5. The loop **continues** until you type `quit`.

---

## 📄 Q&A File Format (`qa_data.txt`)

Each line follows this simple format:

```
question? | Answer goes here.
```

**Example:**

```
what is your name? | My name is Mujahid.
how are you? | I am fine, thank you for asking!
what is python? | Python is a popular programming language known for being easy to read and write.
who created you? | I was created by Mujahid using Python.
bye | Goodbye! Have a great day!
```

> ✅ Use `|` as the separator between question and answer.  
> ✅ You can add as many lines as you want.  
> ✅ Questions are case-insensitive — `What is Python?` and `what is python?` both work.

---

## 🚀 Getting Started

### Prerequisites

- Python 3.x installed on your machine  
- No extra libraries needed — uses only built-in Python!

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/your-username/qa-chatbot.git

# 2. Navigate into the project folder
cd qa-chatbot

# 3. Run the chatbot
python chatbot.py
```

---

## ✏️ Adding Your Own Q&A

Open `qa_data.txt` and simply add a new line:

```
what is your hobby? | I love coding in Python!
where are you from? | I am from Pakistan.
what time is it? | I am a bot, I cannot check the time!
```

Save the file and run the bot again — it will automatically pick up the new questions.

---

## 🧠 Features

| Feature | Details |
|---|---|
| 📂 File-based knowledge | All Q&A stored in a simple `.txt` file |
| 🔍 Exact + Partial Matching | Handles both precise and loose phrasing |
| 🔁 Continuous Loop | Keeps chatting until you type `quit` |
| 🔡 Case Insensitive | Works regardless of uppercase/lowercase |
| ⚡ No Dependencies | Pure Python, no `pip install` needed |

---

## 🛠️ Built With

- **Python 3** — Core language
- **No external libraries** — 100% standard library

---

## 🙋 Author

**Mujahid**  
Built as a beginner Python project to demonstrate file I/O, dictionaries, loops, and functions.

---

## 📜 License

This project is open source and available under the [MIT License](LICENSE).
