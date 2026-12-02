
# StudyBuddy Chatbot

A rule-based chatbot developed in Python as part of my university coursework.

StudyBuddy provides students with simple suggestions for managing study-related stress and emotions through predefined conversational paths.

## Features

- Emotion and intent recognition using regular expressions.
- Text preprocessing through lowercasing, punctuation removal and stemming.
- Predefined conversation patterns and responses stored in JSON.
- Multi-turn conversations using conversation state tracking.
- Input validation and fallback responses.
- Basic personalisation through name recognition.

## Technologies Used

- Python
- NLTK (Natural Language Toolkit)
- Pandas
- Regular Expressions (Regex)
- JSON

## Project Structure

- `chatbot.py` - Main chatbot implementation.
- `intents.json` - Predefined intent patterns and responses.
- `requirements.txt` - Required Python packages.

## Screenshots

### Stress Conversation
![Stress Conversation](screenshots/stress-conversation.png)

### Happy Conversation
![Happy Conversation](screenshots/happy-conversation.png)

### Input Validation
![Input Validation](screenshots/input-validation.png)


## Installation and Setup

### Requirements

- Python (tested with Python 3.14.2)
- pip

### 1. Create a virtual environment

Open a terminal in the project directory and run:

```bash
python -m venv .venv
```

### 2. Activate the virtual environment

For Windows (PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

For macOS or Linux:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Run the chatbot

```bash
python chatbot.py
```

Type `exit` or `quit` to end the conversation.

## Limitations

StudyBuddy is a rule-based chatbot that relies on predefined patterns and responses. It does not use machine learning or generative AI and may not recognise inputs outside its defined conversation paths.

This project is intended for educational purposes and is not a substitute for professional mental health support.

## Acknowledgements

Developed as part of university coursework. The original Jupyter Notebook implementation was adapted into a standalone Python script.
