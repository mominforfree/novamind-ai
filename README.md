# NovaMind AI

NovaMind AI is a Streamlit-based AI chatbot workspace powered by OpenAI.

It is designed for general-purpose help, coding, debugging, learning, writing, project planning, productivity, and problem-solving. The app includes multiple chat sessions, archived chats, persistent local chat history, and a clean custom dark UI.

---

## Overview

NovaMind AI is a personal AI assistant app built with Python and Streamlit.

The main goal of this project is to create a simple but powerful ChatGPT-style workspace where users can:

- Ask questions
- Write and debug code
- Learn new concepts
- Plan projects
- Get productivity help
- Store chat history locally
- Archive and restore old conversations

The app uses the OpenAI API to generate responses and stores all chat data locally in a JSON file.

---

## Features

- AI chatbot powered by OpenAI
- Streamlit web interface
- Multiple chat sessions
- New chat creation
- Auto-generated chat titles
- Archive current chat
- Restore archived chats
- Delete archived chats
- Persistent local chat history
- Custom dark UI design
- Gradient background and animated elements
- Sidebar chat management
- Clean chat message interface
- Environment variable support using `.env`

---

## Tech Stack

This project uses:

- Python
- Streamlit
- OpenAI API
- python-dotenv
- JSON file storage
- HTML/CSS inside Streamlit for custom styling

---

## Project Structure

```text
NovaMind-AI/
│
├── app.py
├── README.md
├── requirements.txt
├── .env.example
├── .gitignore
│
└── chats.json
