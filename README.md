# AI Chatbot - Universal Template

A professional, fully dynamic AI chatbot system that can be customized for ANY business (Hospital, E-commerce, Education, Restaurant, etc.) with simple configuration changes.

---

## 🚀 Quick Start (2 Minutes)

### 1. Start Backend
```bash
cd backend
python3 main.py
```

### 2. Start Frontend (New Terminal)
```bash
cd frontend
npm start
```

### 3. Open Browser
```
http://localhost:3000
```

**Done!** Your chatbot is running.

---

## 📁 Project Structure

```
chat bot/
├── backend/
│   ├── main.py              # FastAPI application
│   ├── knowledge_base.py    # Content & responses (EDIT THIS)
│   ├── config.py            # Settings & branding (EDIT THIS)
│   ├── logger.py            # Analytics logging
│   ├── rate_limiter.py      # Abuse prevention
│   ├── requirements.txt     # Python dependencies
│   └── logs/                # Auto-generated logs
│
├── frontend/
│   ├── src/
│   │   ├── App.js          # React application
│   │   ├── App.css         # Styles
│   │   ├── index.js        # Entry point
│   │   └── index.css       # Global styles
│   ├── public/index.html
│   └── package.json
│
├── QUICK_EMBED.html         # Demo website example
├── README.md                # This file
└── .gitignore
```

---

## 🎯 Features

### Backend
✅ Advanced AI with intent analysis & sentiment detection  
✅ 100% dynamic - all settings from config file  
✅ Rate limiting (prevents abuse)  
✅ Analytics & logging  
✅ RESTful API with 9 endpoints  
✅ Modular knowledge base  

### Frontend
✅ Fully dynamic - loads everything from backend  
✅ Overlay widget (floating chat button)  
✅ Beautiful feedback system (thumbs up/down)  
✅ Isolated CSS (no conflicts with parent website)  
✅ Responsive (mobile & desktop)  
✅ Customizable colors & branding  

### Intelligence
✅ Understands user questions  
✅ Detects sentiment & urgency  
✅ Context-aware responses  
✅ Confidence scoring  
✅ Multi-intent analysis  

---

## 📝 Installation

### Prerequisites
- Python 3.8+ (use `python3` on macOS)
- Node.js 14+
- npm

### Backend Setup
```bash
cd backend
pip3 install --trusted-host pypi.org --trusted-host pypi.python.org --trusted-host files.pythonhosted.org -r requirements.txt
```

### Frontend Setup
```bash
cd frontend
npm install
```

---

## 🎨 Customization (5 Minutes)

### Step 1: Edit Configuration

Open `backend/config.py` and change:

```python
# Your branding
CHATBOT_NAME = "Your Business AI"
ORGANIZATION_NAME = "Your Company Name"

# Contact info
PRIMARY_PHONE = "(555) 123-4567"
EMAIL = "info@yourcompany.com"

# Colors
PRIMARY_COLOR = "#4F46E5"  # Your brand color

# Avatar text
BOT_AVATAR_TEXT = "AI"
USER_AVATAR_TEXT = "YOU"

# Widget size
WIDGET_WIDTH = 400
WIDGET_HEIGHT = 600
```

### Step 2: Edit Content

Open `backend/knowledge_base.py` and edit:

```python
KNOWLEDGE_BASE = {
    "your_category": {
        "keywords": ["your", "business", "keywords"],
        "responses": [
            "Your business response here...",
            "Alternative response..."
        ]
    }
}
```

### Step 3: Restart Backend
```bash
# Press CTRL+C, then:
python3 main.py
```

**All changes automatically apply!** Frontend loads everything from backend config.

---

## 🌐 Embed on Any Website

Add these 2 lines before `</body>` tag:

```html
<div id="root"></div>
<script src="http://localhost:3000/static/js/bundle.js"></script>
```

### For Production

1. **Build Frontend:**
```bash
cd frontend
npm run build
```

2. **Upload `build/` folder to your server**

3. **Embed code:**
```html
<div id="root"></div>
<script src="https://your-cdn.com/chatbot/main.js"></script>
```

### Test Embed

Open `QUICK_EMBED.html` in browser to see a working example.

---

## 🔧 What's Dynamic

### From Backend Config (`config.py`):

**Everything loads automatically:**

1. **Chatbot Name** - Shows in header
2. **Organization Name** - Shows in footer & welcome
3. **Phone & Email** - Shows in footer
4. **Colors** - Primary, success, error colors
5. **Avatar Text** - BOT, YOU, AI, etc.
6. **Status Text** - "Online", "Available 24/7", etc.
7. **Welcome Message** - Auto-formatted
8. **Footer Text** - Auto-formatted
9. **Widget Size** - Width & height
10. **Features** - Enable/disable feedback, confidence, etc.
11. **Categories** - Loaded from knowledge base
12. **Suggested Questions** - Generated from categories
13. **Rate Limiting** - Requests per minute
14. **Contact Info** - Phone, emergency, email

### How It Works:

```
Frontend Starts
    ↓
Calls /config API
    ↓
Loads all settings from backend
    ↓
Applies colors (CSS variables)
    ↓
Sets welcome message
    ↓
Loads categories
    ↓
Generates suggested questions
    ↓
Everything is dynamic!
```

---

## 📖 Complete API Endpoints

### GET /
Returns API information

### GET /config
**Returns all dynamic configuration** (Frontend uses this!)

### GET /health
Health check

### GET /stats
Usage statistics

### GET /analytics
Today's analytics (from logs)

### GET /categories
All knowledge categories

### POST /chat
Send message, get response

### GET /conversations/{id}
Get conversation history

### DELETE /conversations/{id}
Delete conversation

### API Documentation
Visit: `http://localhost:8000/docs`

---

## 🎯 Examples: Change Business Type

### Example 1: Hospital → E-Commerce

**Edit `backend/config.py`:**
```python
CHATBOT_NAME = "Shopping Assistant"
ORGANIZATION_NAME = "Your Store Name"
PRIMARY_PHONE = "(555) 999-8888"
```

**Edit `backend/knowledge_base.py`:**
```python
KNOWLEDGE_BASE = {
    "products": {
        "keywords": ["product", "item", "buy", "shop"],
        "responses": ["Browse our products at www.store.com"]
    },
    "orders": {
        "keywords": ["order", "track", "delivery"],
        "responses": ["Track your order at www.store.com/track"]
    }
}
```

**Restart backend** - Done! Now it's an e-commerce chatbot.

### Example 2: Hospital → Restaurant

**Edit `backend/config.py`:**
```python
CHATBOT_NAME = "Restaurant Assistant"
ORGANIZATION_NAME = "Delicious Bites Restaurant"
```

**Edit `backend/knowledge_base.py`:**
```python
KNOWLEDGE_BASE = {
    "menu": {
        "keywords": ["menu", "food", "dishes"],
        "responses": ["View our menu at www.restaurant.com/menu"]
    },
    "reservation": {
        "keywords": ["reserve", "book", "table"],
        "responses": ["Book a table: (555) 777-6666"]
    }
}
```

**Restart** - Now it's a restaurant chatbot!

---

## 🔒 Production Deployment

### Backend

**Deploy to:**
- Heroku
- AWS EC2
- DigitalOcean
- Google Cloud

**Update `backend/config.py`:**
```python
ALLOWED_ORIGINS = ["https://yourwebsite.com"]
```

**Run with production server:**
```bash
pip install gunicorn
gunicorn -w 4 -k uvicorn.workers.UvicornWorker main:app
```

### Frontend

**Build:**
```bash
cd frontend
npm run build
```

**Deploy `build/` folder to:**
- Netlify
- Vercel
- AWS S3
- Your CDN

---

## 🧪 Testing

### Test Config Changes

1. Edit `backend/config.py`
2. Change `CHATBOT_NAME = "Test Bot"`
3. Restart backend: `python3 main.py`
4. Refresh browser
5. Header should show "Test Bot"

### Test Color Changes

1. Edit `backend/config.py`
2. Change `PRIMARY_COLOR = "#EF4444"` (red)
3. Restart backend
4. Refresh browser
5. Buttons should be red

### Test Knowledge Base

1. Edit `backend/knowledge_base.py`
2. Add new category or change responses
3. Restart backend
4. Test in chat

---

## 📞 Support & Help

### Common Issues

**Backend won't start:**
- Use `python3` not `python` (macOS)
- Use `pip3` not `pip` (macOS)
- Check port 8000 is free

**Frontend errors:**
- Run `npm install`
- Check backend is running
- Clear browser cache

**Changes not applying:**
- Restart backend after config/knowledge base changes
- Refresh browser (hard refresh: CMD+Shift+R)

**Widget not showing on website:**
- Check backend is running
- Verify CORS settings
- Check browser console for errors

---

## 🎨 Advanced Customization

### Change Widget Position

Edit `frontend/src/App.css`:

Find `.chat-trigger` and `.chat-container` - change `bottom` and `right` values.

### Add New Categories

Edit `backend/knowledge_base.py`:

```python
"new_category": {
    "keywords": ["keyword1", "keyword2"],
    "responses": [
        "Response 1",
        "Response 2"
    ]
}
```

### Disable Features

Edit `backend/config.py`:

```python
ENABLE_FEEDBACK_BUTTONS = False
ENABLE_CONFIDENCE_SCORE = False
```

---

## 📊 Analytics

View today's statistics:
```bash
curl http://localhost:8000/analytics
```

Check logs:
```bash
cat backend/logs/chat_log_YYYY-MM-DD.jsonl
```

---

## 🔐 Security (Production)

1. **Update CORS:**
```python
ALLOWED_ORIGINS = ["https://yourwebsite.com"]
```

2. **Enable HTTPS** (required for production)

3. **Rate limiting** already enabled (60 req/min)

4. **Input validation** already implemented

5. **No sensitive data** in logs

---

## 📦 What You Get

### Core Files (Essential):
- `backend/main.py` - Application logic
- `backend/knowledge_base.py` - Content (customize this)
- `backend/config.py` - Settings (customize this)
- `backend/requirements.txt` - Dependencies
- `frontend/src/App.js` - React app
- `frontend/src/App.css` - Styles

### Utility Files:
- `backend/logger.py` - Analytics
- `backend/rate_limiter.py` - Security

### Documentation:
- `README.md` - This file (complete guide)
- `QUICK_EMBED.html` - Demo example

---

## 🎯 How Dynamic System Works

### Frontend loads from Backend:

1. **On Startup:** Frontend calls `/config` API
2. **Gets:** All branding, colors, text, settings
3. **Applies:** Colors via CSS variables
4. **Shows:** Dynamic welcome message
5. **Loads:** Categories and generates suggested questions
6. **Updates:** All UI elements with config values

### You Change Backend → Frontend Updates Automatically:

1. Edit `config.py`
2. Restart backend
3. Frontend fetches new config
4. Everything updates!

**No frontend code changes needed!**

---

## 💡 Quick Reference

### Change Chatbot Name (Header):
```python
# backend/config.py
CHATBOT_NAME = "Your Bot Name"
```

### Change Organization (Footer/Welcome):
```python
# backend/config.py
ORGANIZATION_NAME = "Your Organization"
```

### Change Color:
```python
# backend/config.py
PRIMARY_COLOR = "#YOUR_HEX_COLOR"
```

### Change Content:
```python
# backend/knowledge_base.py
KNOWLEDGE_BASE = { ... }
```

### Restart Backend:
```bash
python3 main.py
```

**Refresh browser - See changes!**

---

## 🌟 Key Advantages

1. **100% Dynamic** - Frontend controlled by backend config
2. **Easy Customization** - Edit 2 files (config.py, knowledge_base.py)
3. **No Code Changes** - Just edit content
4. **Any Business** - Hospital, Store, School, Restaurant, etc.
5. **Production Ready** - Logging, rate limiting, security
6. **Easy Embed** - 2 lines of code
7. **Intelligent** - AI understands questions
8. **Professional** - Modern UI, smooth animations

---

## 📋 Files You Need to Edit

### For ANY Business:

**1. `backend/config.py`** - All settings
- Chatbot name
- Organization name
- Phone, email, address
- Colors
- Feature toggles

**2. `backend/knowledge_base.py`** - All content
- Categories
- Keywords
- Responses
- FAQs

**That's it!** Everything else works automatically.

---

## 🔄 Testing Dynamic System

### Test 1: Change Name
1. Edit `config.py`: `CHATBOT_NAME = "Test Bot"`
2. Restart backend
3. Refresh browser
4. Header shows "Test Bot" ✓

### Test 2: Change Color
1. Edit `config.py`: `PRIMARY_COLOR = "#EF4444"`
2. Restart backend
3. Refresh browser
4. Red buttons ✓

### Test 3: Change Phone
1. Edit `config.py`: `PRIMARY_PHONE = "(999) 888-7777"`
2. Restart backend
3. Refresh browser
4. Footer shows new number ✓

---

## 🚀 Production Deployment

### Backend
```bash
# Deploy to Heroku, AWS, DigitalOcean, etc.
pip install gunicorn
gunicorn -w 4 -k uvicorn.workers.UvicornWorker main:app
```

### Frontend
```bash
cd frontend
npm run build
# Upload build/ folder to Netlify, Vercel, AWS S3, etc.
```

### Update Production Config
```python
ALLOWED_ORIGINS = ["https://yourwebsite.com"]
```

---

## 📞 Support

### Issues?

1. Check backend is running: `http://localhost:8000/health`
2. Check frontend: `http://localhost:3000`
3. Check browser console for errors (F12)
4. Verify config loaded: `http://localhost:8000/config`

### Contact

- Backend API: Port 8000
- Frontend UI: Port 3000
- Check logs: `backend/logs/`

---

## 🎁 What Makes This Special

1. **Fully Dynamic** - Change config file, everything updates
2. **Universal** - Use for any business type
3. **No Coding** - Just edit text files
4. **Production Grade** - Logging, security, analytics
5. **Easy Embed** - Works on any website
6. **Intelligent** - AI understands context
7. **Beautiful** - Modern, professional UI
8. **Complete** - Everything included

---

## 📚 Documentation Structure

This README contains:
- ✅ Quick Start
- ✅ Installation
- ✅ Customization
- ✅ Deployment
- ✅ Testing
- ✅ Troubleshooting
- ✅ API Reference

---

## 💻 Technology Stack

**Backend:** Python, FastAPI, Uvicorn  
**Frontend:** React, Axios, CSS3  
**Features:** AI/NLP, Logging, Rate Limiting, Analytics

---

## 🎯 Summary

**Total Setup Time:** 2 minutes  
**Customization Time:** 5-10 minutes  
**Files to Edit:** 2 (`config.py`, `knowledge_base.py`)  
**Lines to Embed:** 2  
**Businesses Supported:** Any  
**Production Ready:** Yes  

---

**Your complete, professional, production-ready AI chatbot system!** 🎉

For demo, open `QUICK_EMBED.html` in your browser.
# chatbot-agent
