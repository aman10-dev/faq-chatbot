# FAQ Chatbot
Customer support chatbot: Python, Flask, NLTK, Sentence Transformers, SQLite.

## Run
    pip install -r requirements.txt
    python app.py
Open http://127.0.0.1:5000. The first run downloads the model.

## Features
- Matches questions by meaning (keyword matching if the model cannot load)
- Say "tell me more" for a follow-up on the last topic
- Logs every exchange to chat.db

Edit faqs.json to change the answers. Production: `gunicorn app:app` (set SECRET_KEY).

## Live demo
https://faq-chatbot-ehz8.onrender.com/

The live demo uses keyword matching to fit free hosting. Run locally for Transformer-based matching.
