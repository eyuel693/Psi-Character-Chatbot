#  Psi Character Chatbot — Emotion-Adaptive Conversational Agent

An advanced chatbot system that dynamically adapts its personality, emotions, and conversational style using **Dieter Dörner’s Psi Theory**and an adjustable **psychological parameter engine**.
Built using **React + Vite (frontend)** and **Flask + LangChain + OpenAI (backend)**.

---

## Project Overview

This project implements an interactive chatbot whose behavior is driven by **Psi Theory**, a cognitive architecture modeling motivation, emotion, goal-directedness, and perception.

Users can adjust psychological sliders (Valence, Arousal, Goal-Directedness, Resolution Level, etc.).
The chatbot’s **tone, emotional expression, and behavior immediately adapt** to those changes.

---

## Core Features

### Psi-Theory Emotional Engine

The bot's behavior changes according to 6 key psychological variables:

* **Valence** (positive ↔ negative)
* **Arousal** (calm ↔ energetic)
* **Selection Threshold** (flexibility in switching goals)
* **Resolution Level** (detail-oriented ↔ fast/rough)
* **Goal-Directedness** (persistent ↔ adaptive)
* **Securing Rate** (need for certainty and checking)

These parameters alter:

* Tone of voice
* Depth of explanation
* Emotional expression
* Stubbornness or adaptability
* Speed vs detail of thinking

---

### Emotion Calculator (Psi → Emotions)

The backend computes emotional intensities:

* Anger
* Sadness

Values adjust dynamically based on the Psi parameters.

---

###  FFM Personality Estimator

Using Psi parameters + conversation history, the bot estimates:

* Openness
* Conscientiousness
* Extraversion
* Agreeableness
* Neuroticism

---

###  Modern UI / UX (React)

* Clean chat window
* Enlarged textarea for comfortable typing
* Auto-scrolling message history
* Dark modern chat container
* Smooth experience with Vite

---

### Modular and Scalable Architecture

* `services/` handles chatbot logic + Psi engine
* `routes/` contains clean API endpoints
* Logging system implemented
* CORS enabled
* Environment variables managed via `.env`

---

## **Project Structure**

```
project/
│
├── frontend/
│   ├── src/
│   │   ├── components/ChatWindow.jsx
│   │   ├── styles/chatWindow.css
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── index.html
│   └── vite.config.js
│
├── backend/
│   ├── app.py
│   ├── wsgi.py
│   ├── routes/chat_routes.py
│   ├── services/
│   │   ├── chatbot_service.py
│   │   └── psi_engine.py
│   ├── prompts/
│   │   ├── psi_theory.txt
│   │   └── system_prompts.py
│   ├── utils/
│   │   ├── logger.py
│   │   └── config.py
│   ├── requirements.txt
│   └── .env
```

---

## How to Run the Project

### **1 Backend Setup (Flask)**

```bash
cd backend
pip install -r requirements.txt
```

Add your OpenAI key to `.env`:

```
OPENAI_API_KEY=your_key_here
```

Run the backend:

```bash
python app.py
```

Backend runs at:
**[http://localhost:5000](http://localhost:5000)**

---

### **2 Frontend Setup (React + Vite)**

```bash
cd frontend
npm install
npm run dev
```

Frontend runs at:
**[http://localhost:5173](http://localhost:5173)**

---
