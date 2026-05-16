# Voice NLP Studio – Speech Recognition & Text-to-Speech System

## Overview

Voice NLP Studio is a Python-based application that integrates Speech Recognition, Natural Language Processing (NLP), and Text-to-Speech (TTS) technologies to create an intelligent voice interaction system.
The application captures voice input from a microphone, converts speech into text, performs NLP-based text analysis, and generates synthesized speech output.

---

## Features

* Real-time Speech-to-Text conversion
* NLP-based text processing
* Text-to-Speech synthesis
* Microphone input support
* Modular Python architecture
* Easy integration with AI/voice assistant systems

---

## Technologies Used

* Python
* SpeechRecognition
* PyAudio
* pyttsx3
* Natural Language Processing (NLP)
* Flask (if web interface is used)

---

## Project Structure

```plaintext
voice-nlp-studio-python/
│
├── src/
│   ├── app.py
│   ├── stt.py
│   ├── tts.py
│   ├── nlp.py
│   └── test_mic.py
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/chaitanyasg064/voice-nlp-studio-python.git
cd voice-nlp-studio-python
```

---

### 2. Create Virtual Environment

```bash
python -m venv .venv
```

Activate virtual environment:

#### Windows

```bash
.venv\Scripts\activate
```

#### Linux / Mac

```bash
source .venv/bin/activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Running the Application

Run the main application:

```bash
python main.py
```

Or run directly from source:

```bash
python src/app.py
```

---

## Modules Description

| Module        | Description                       |
| ------------- | --------------------------------- |
| `stt.py`      | Handles Speech-to-Text conversion |
| `tts.py`      | Handles Text-to-Speech synthesis  |
| `nlp.py`      | Performs NLP text analysis        |
| `test_mic.py` | Tests microphone functionality    |
| `app.py`      | Main application logic            |

---

## Future Enhancements

* Multilingual speech recognition
* Emotion detection from speech
* Voice assistant integration
* Cloud deployment support
* Real-time chatbot interaction

---

## Applications

* Voice-controlled systems
* Accessibility tools
* Smart assistants
* AI-based conversational interfaces
* Educational NLP systems

---

## Author

Chaitanya S G

---

## License

This project is developed for educational and learning purposes.
