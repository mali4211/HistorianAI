HistorianAI

An interactive AI-powered history assistant that answers historical questions, performs role-play conversations with historical figures, and explores alternate history scenarios.

What is HistorianAI?

HistorianAI is a custom AI chatbot that:

Explains historical events clearly

Takes on the persona of real historical figures (first-person speech)

Simulates alternate historical timelines (“What if Napoleon won at Waterloo?”)

Clarifies disputed historical narratives

Encourages curiosity-driven historical exploration

Features
History Teacher Mode

Explains:

people

eras

wars

empires

civilizations

cultural developments

economic / political factors

Example:

Explain the rise and fall of the Byzantine Empire.

Role-Play Mode

You can “talk to” historical figures in first person.

Example:

Speak as Cleopatra — what were your political goals?

Alternate History Mode

You can ask:

What if the Mongols invaded Japan successfully?

AI answers using:

historical logic

known realistic constraints

plausible outcomes

Tech Stack
Frontend:

HTML

CSS

JavaScript

Backend:

Python

FastAPI

Uvicorn

AI Model:

OpenAI GPT API (gpt-4.1-mini or later)

Project Structure
HistorianAI/
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
└── backend/
    └── main.py

Environment Variables

The backend uses an OpenAI API key stored in runtime:

$env:OPENAI_API_KEY="sk-proj-..."


Never commit your API key to GitHub.
Use .gitignore to exclude secrets.

Installation & Running Locally
1) Install dependencies:
python -m pip install fastapi uvicorn openai

2️) Set the API key (PowerShell):
$env:OPENAI_API_KEY="sk-proj-..."

3️) Run the backend:
cd backend
python -m uvicorn main:app --reload --port 8000


Should see:

Application startup complete.

4️) Run the frontend

Option A — open index.html in browser
Option B — run static server:

cd frontend
python -m http.server 5500


Visit:

http://127.0.0.1:5500
Example Usage

User:

Who was Genghis Khan?

HistorianAI:

Genghis Khan, born Temüjin around 1162, united the Mongol tribes…

User:

Speak as Julius Caesar.

HistorianAI (role-play):

I am Gaius Julius Caesar. In 49 BC I crossed the Rubicon because…

User:

What if the Aztecs had gunpowder?

HistorianAI (alt-history):

Hypothetically — if the Aztecs possessed gunpowder-based weapons…

Future Enhancements (Planned)

Persistent chat memory

User conversation history

Account login system

Historical document citation references

Timeline visualization engine

Interactive maps

Audio generation (voices for historical figures)

Mobile app version

Deployment on Render / Vercel / Netlify

Contributing

Pull requests are welcome!
If you'd like to contribute:

Fork the repository

Create a branch

Commit changes

Submit a pull request

Author:

Rafay Malik
Developer & Creator
History & AI enthusiast

📄 License

This project is licensed under MIT — feel free to modify and build upon it.
