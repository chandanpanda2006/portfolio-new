# Chandan Panda — Portfolio Website

A premium, fully-responsive portfolio web app for **Chandan Panda**, a Computer Science student and Software Engineer based in Berhampur, India.

Built with **HTML, CSS, JavaScript** + a **Flask backend** for secure AI chatbot integration via the **Groq API**.

---

## ✨ Features

- 🎨 **Dark / Light Theme** with `localStorage` persistence
- ✨ **Particle Canvas Animation** background
- ⌨️ **Typewriter Effect** in the hero section
- 🔮 **Animated Orbital Rings** graphic
- 📊 **Animated Skill Bars** (triggered on scroll)
- 🃏 **Glassmorphism Project Cards** with hover effects
- ⏱️ **Experience Timeline**
- 📱 **Fully Responsive** — mobile hamburger navigation
- 📬 **Contact Form** with loading state
- 🤖 **AI Chatbot** — powered by Groq (Llama 3.1), trained on resume data, minimizable floating widget

---

## 📁 Project Structure

```
resume1/
├── portfolio/           # Static frontend files
│   ├── index.html
│   ├── style.css
│   ├── script.js
│   ├── chatbot.css
│   ├── chatbot.js
│   └── assets/          # Project thumbnails
├── server.py            # Flask backend (serves site + Groq proxy)
├── requirements.txt
├── Procfile             # For Render / Heroku deployment
├── .env                 # Local environment variables (NOT committed to Git)
├── .env.example         # Template for environment variables
└── README.md
```

---

## 🚀 Deploy on Render

### 1. Push to GitHub

```bash
git init
git add .
git commit -m "Initial portfolio commit"
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
git push -u origin main
```

> ⚠️ Make sure `.env` is in your `.gitignore` before pushing!

### 2. Create a Web Service on Render

1. Go to [render.com](https://render.com) → **New → Web Service**
2. Connect your GitHub repository
3. Configure:
   - **Name:** `chandan-portfolio`
   - **Runtime:** Python 3
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn server:app`
4. Add **Environment Variables** in the Render dashboard:
   - `GROQ_API_KEY` = your Groq API key
   - `PORT` = `5000` (Render sets `$PORT` automatically, but this is a fallback)
5. Click **Create Web Service** ✅

Your site will be live at: `https://chandan-portfolio.onrender.com`

---

## 🛠️ Run Locally

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Set up environment (the .env file is already configured)
# No extra steps needed — python-dotenv loads it automatically.

# 3. Start the server
python server.py
```

Then open [http://localhost:5000](http://localhost:5000) in your browser.

---

## 🤖 AI Chatbot

The chatbot is powered by **Groq's Llama 3.1 8B Instant** model. It has been pre-trained with a detailed system prompt containing:

- Name, title, contact information
- Education (NIST University, B.Sc. CS, 2024–2028)
- Work experience (Software Developer, Help Desk Analyst)
- Technical skills (C++, Java, Python, etc.)
- Projects (AI Logic Engine, Support Portal, Automation Scripts)

The Groq API key is **never exposed** to the browser — all AI calls are proxied through the Flask `/api/chat` endpoint.

---

## 📬 Contact

| | |
|---|---|
| **Email** | cp158838@gmail.com |
| **Phone** | 9337014049 |
| **Location** | Berhampur, Odisha, India |

---

© 2026 Chandan Panda. All Rights Reserved.
