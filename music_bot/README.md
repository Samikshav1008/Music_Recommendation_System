# 🎵 MoodTunes – Music Recommendation Chatbot

A beautiful Flask web app that recommends songs based on your mood or preferred language.

## Features
- 🎭 13 Mood/Language categories (Happy, Sad, Energetic, Romantic, etc.)
- 🌏 Regional language support: Hindi, Marathi, Kannada, Tamil, Telugu
- 🚀 130+ songs with YouTube links
- ✨ Beautiful dark UI with animated backgrounds
- 🔐 User authentication (login/signup)
- 💬 Interactive chat interface

## Setup & Run

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the app:
   ```bash
   python app.py
   ```

3. Open your browser at: http://localhost:5000

## Default Test Accounts
- Username: `user1` / Password: `password1`
- Username: `manisha` / Password: `1234`

## Project Structure
```
music_bot/
├── app.py              # Flask application
├── requirements.txt    # Python dependencies
├── data/
│   ├── songs.json      # Song database (130+ songs)
│   └── users.json      # User credentials
└── templates/
    ├── welcome.html    # Landing page
    ├── login.html      # Login page
    ├── signup.html     # Signup page
    ├── chatbot.html    # Main chat interface
    └── thank_you.html  # Logout page
```
