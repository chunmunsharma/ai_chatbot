# Mini AI Chatbot 🤖

A lightweight, rule-based Python chatbot that greets users based on the time of day, responds dynamically to basic questions or emotional inputs, and features a realistic processing delay.

## ✨ Features

- **Time-Aware Greetings:** Greets you with "Good morning", "Good afternoon", "Good evening", or "Good night" based on your local system time.
- **Rule-Based Intelligence:** Uses keyword-matching logic to detect user intent.
- **Emotion Recognition:** Responds empathetically to emotional triggers like `happy`, `sad`, `bad`, or `tired`.
- **Human-like Delay:** Simulates a realistic chat experience with a 1-second "thinking" pause using Python's `time` module.
- **Case-Insensitive Processing:** Understands inputs regardless of capitalisation (e.g., "HELLO", "Hello", and "hello" all work).

## 🚀 Getting Started

### Prerequisites

You only need **Python 3.x** installed on your system. This project relies entirely on built-in libraries (`datetime` and `time`), so no external packages are required.

### Installation & Running

1. **Clone or download** this repository.
2. Open your terminal or command prompt in the project directory.
3. Run the script using the following command:

```bash
python chatbot.py
```

## 💬 Sample Interaction

```text
Welcome, enter your name: Rohan
Good afternoon, Rohan
Namaste! Welcome to the AI chatbot
You can ask me basic questions, Type 'bye' to exit from the bot

please ask your question: hello
Bot is thinking...
Bot Response: Hi, welcome, how can I help you?

please ask your question: I am feeling sad today
Bot is thinking...
Bot Response: I am sorry to hear that. Remember that tough times don't last forever.

please ask your question: bye
bot responses : goodbye! have a great day!
```

## 🧠 Supported Keywords

The chatbot currently recognizes and responds to sentences containing these keywords:
* `hello`
* `how are you`
* `who are you`
* `motivate me`
* `happy` / `good`
* `sad` / `bad`
* `tired`

## 🛠️ How to Customize Responses

You can easily expand the chatbot's memory by adding new key-value pairs to the `responses` dictionary inside the script:

```python
responses = {
    "hello": "Hi, welcome, how can I help you?",
    # Add your own custom trigger and response below:
    "joke": "Why don't scientists trust atoms? Because they make up everything!"
}
```

## 📄 License

This project is open-source and free to use for educational purposes.
