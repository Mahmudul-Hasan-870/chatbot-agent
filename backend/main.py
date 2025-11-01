from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional, Dict
import uvicorn
from datetime import datetime
import random
import os
from knowledge_base import KNOWLEDGE_BASE, is_emergency, detect_sentiment
from logger import ChatLogger
from rate_limiter import rate_limiter

# Try to import config, use defaults if not available
try:
    from config import (
        API_TITLE, API_VERSION, CHATBOT_DESCRIPTION, ORGANIZATION_NAME,
        PRIMARY_PHONE, EMERGENCY_PHONE, EMAIL, ALLOWED_ORIGINS,
        MAX_CONVERSATION_LENGTH, CONFIDENCE_THRESHOLD, CHATBOT_NAME,
        PRIMARY_COLOR, SUCCESS_COLOR, ERROR_COLOR, BOT_AVATAR_TEXT,
        USER_AVATAR_TEXT, STATUS_TEXT, WELCOME_MESSAGE_TEMPLATE,
        FOOTER_TEXT_TEMPLATE, ENABLE_FEEDBACK_BUTTONS, ENABLE_CONFIDENCE_SCORE,
        WIDGET_WIDTH, WIDGET_HEIGHT, RATE_LIMIT_REQUESTS, RATE_LIMIT_WINDOW
    )
except ImportError:
    # Default configuration if config.py not found
    API_TITLE = "AI Chatbot API"
    API_VERSION = "2.0.0"
    CHATBOT_DESCRIPTION = "Professional AI-powered chatbot system"
    CHATBOT_NAME = "AI Assistant"
    ORGANIZATION_NAME = "Your Organization"
    PRIMARY_PHONE = "(555) 123-4567"
    EMERGENCY_PHONE = "911"
    EMAIL = "info@example.com"
    ALLOWED_ORIGINS = ["*"]
    MAX_CONVERSATION_LENGTH = 100
    CONFIDENCE_THRESHOLD = 0.3
    PRIMARY_COLOR = "#4F46E5"
    SUCCESS_COLOR = "#10B981"
    ERROR_COLOR = "#EF4444"
    BOT_AVATAR_TEXT = "AI"
    USER_AVATAR_TEXT = "YOU"
    STATUS_TEXT = "Online"
    WELCOME_MESSAGE_TEMPLATE = "Welcome! I'm your AI assistant. How can I help you today?"
    FOOTER_TEXT_TEMPLATE = "{org_name}"
    ENABLE_FEEDBACK_BUTTONS = True
    ENABLE_CONFIDENCE_SCORE = False
    WIDGET_WIDTH = 400
    WIDGET_HEIGHT = 600
    RATE_LIMIT_REQUESTS = 60
    RATE_LIMIT_WINDOW = 60

app = FastAPI(
    title=API_TITLE,
    version=API_VERSION,
    description=CHATBOT_DESCRIPTION
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Message(BaseModel):
    text: str
    sender: str
    timestamp: Optional[str] = None
    category: Optional[str] = None

class ChatRequest(BaseModel):
    message: str
    conversation_id: Optional[str] = None
    context: Optional[Dict] = None

class ChatResponse(BaseModel):
    response: str
    conversation_id: str
    timestamp: str
    category: str
    confidence: float

conversations = {}

def calculate_confidence(message: str, keywords: List[str]) -> float:
    """
    Calculate confidence score based on keyword matching
    
    Args:
        message: User's message
        keywords: List of keywords for a category
        
    Returns:
        float: Confidence score between 0 and 1
    """
    message_lower = message.lower()
    
    # Count exact keyword matches
    exact_matches = sum(1 for keyword in keywords if keyword in message_lower)
    
    # Give higher weight to longer keyword matches
    weighted_matches = sum(len(keyword.split()) for keyword in keywords if keyword in message_lower)
    
    # Calculate confidence with weighted scoring
    if exact_matches == 0:
        return 0.0
    
    base_confidence = exact_matches / max(len(keywords) * 0.2, 1)
    weighted_confidence = weighted_matches / max(len(keywords) * 0.3, 1)
    
    return min((base_confidence + weighted_confidence) / 2, 1.0)


def analyze_user_intent(message: str) -> Dict[str, any]:
    """
    Analyze user message to understand intent and context
    
    Args:
        message: User's input message
        
    Returns:
        dict: Intent analysis with category scores
    """
    message_lower = message.lower()
    intent_scores = {}
    
    # Calculate scores for all categories
    for category, data in KNOWLEDGE_BASE.items():
        score = calculate_confidence(message, data["keywords"])
        if score > 0:
            intent_scores[category] = score
    
    # Sort by confidence
    sorted_intents = sorted(intent_scores.items(), key=lambda x: x[1], reverse=True)
    
    return {
        "primary_intent": sorted_intents[0] if sorted_intents else ("general", 0.0),
        "all_intents": sorted_intents,
        "is_question": any(q in message_lower for q in ["?", "how", "what", "when", "where", "who", "can", "do you", "is there"]),
        "is_urgent": any(u in message_lower for u in ["urgent", "now", "asap", "immediately", "quickly"]),
        "message_length": len(message.split())
    }


def generate_contextual_response(message: str, intent_analysis: Dict) -> str:
    """
    Generate intelligent, context-aware response
    
    Args:
        message: User's original message
        intent_analysis: Intent analysis data
        
    Returns:
        str: Contextual response
    """
    primary_category, confidence = intent_analysis["primary_intent"]
    
    # High confidence - give specific answer
    if confidence > 0.5 and primary_category in KNOWLEDGE_BASE:
        responses = KNOWLEDGE_BASE[primary_category]["responses"]
        base_response = random.choice(responses)
        
        # Add personalization based on urgency
        if intent_analysis["is_urgent"]:
            base_response = "I understand this is urgent.\n\n" + base_response
        
        return base_response
    
    # Medium confidence - acknowledge and provide relevant info
    elif confidence > 0.2 and primary_category in KNOWLEDGE_BASE:
        responses = KNOWLEDGE_BASE[primary_category]["responses"]
        return random.choice(responses)
    
    # Low confidence - ask for clarification but be helpful
    else:
        clarification_responses = [
            f"I want to make sure I understand correctly.\n\nI can help you with:\n\n- Booking appointments with our specialists\n- Information about our departments and services\n- Emergency care guidance\n- Lab tests and diagnostics\n- Insurance and billing questions\n- Visiting hours and hospital policies\n\nCould you please tell me specifically what you need?",
            f"I'm here to help! To give you the most accurate information, could you clarify if you need:\n\n• Appointment scheduling?\n• Department information?\n• Doctor consultations?\n• Emergency services?\n• Lab test details?\n• Insurance information?\n\nWhat would be most helpful for you?",
            f"I'd love to assist you better!\n\nOur hospital offers comprehensive services. Are you looking for:\n\n- Medical appointments\n- Department details\n- Doctor availability\n- Emergency care info\n- Diagnostic services\n- Billing information\n\nPlease let me know so I can provide specific information.",
            f"Thank you for reaching out!\n\nI can provide detailed information about:\n\n✓ Scheduling appointments\n✓ Our medical departments\n✓ Available specialists\n✓ Emergency services (24/7)\n✓ Lab and diagnostic tests\n✓ Insurance coverage\n\nWhat specific information would help you most?"
        ]
        return random.choice(clarification_responses)


def get_bot_response(message: str) -> tuple[str, str, float]:
    """
    Generate intelligent, context-aware bot response with sentiment analysis
    
    Args:
        message: User's input message
        
    Returns:
        tuple: (response_text, category, confidence_score)
    """
    # Detect sentiment for better responses
    sentiment = detect_sentiment(message)
    
    # Check for emergency first
    if is_emergency(message):
        emergency_response = random.choice(KNOWLEDGE_BASE["emergency"]["responses"])
        return emergency_response, "emergency", 1.0
    
    # Handle sentiment-based responses
    if sentiment == "grateful" and "thanks" in KNOWLEDGE_BASE:
        response = random.choice(KNOWLEDGE_BASE["thanks"]["responses"])
        return response, "thanks", 0.95
    
    if sentiment == "confused":
        clarification = "I understand you need more clarity. Let me help you better.\n\n"
        intent_analysis = analyze_user_intent(message)
        response = clarification + generate_contextual_response(message, intent_analysis)
        primary_category, confidence = intent_analysis["primary_intent"]
        return response, primary_category, max(confidence, 0.7)
    
    # Analyze user intent
    intent_analysis = analyze_user_intent(message)
    
    # Generate contextual response
    response = generate_contextual_response(message, intent_analysis)
    
    # Get primary category and confidence
    primary_category, confidence = intent_analysis["primary_intent"]
    
    # Adjust confidence based on question type
    if intent_analysis["is_question"] and confidence > 0:
        confidence = min(confidence + 0.15, 1.0)  # Boost confidence for questions
    
    # Add greeting if it's a short message with low confidence
    if intent_analysis["message_length"] <= 3 and confidence < 0.3:
        if "greetings" in KNOWLEDGE_BASE:
            response = random.choice(KNOWLEDGE_BASE["greetings"]["responses"])
            return response, "greetings", 0.8
    
    return response, primary_category, confidence

@app.get("/")
async def root():
    return {
        "message": API_TITLE,
        "version": API_VERSION,
        "description": CHATBOT_DESCRIPTION,
        "organization": ORGANIZATION_NAME,
        "endpoints": {
            "/chat": "POST - Send a message to the AI assistant",
            "/health": "GET - Check API health status",
            "/stats": "GET - Get chatbot usage statistics",
            "/analytics": "GET - Get detailed analytics",
            "/categories": "GET - Get available knowledge categories",
            "/config": "GET - Get chatbot configuration",
            "/conversations/{id}": "GET - Get conversation history",
            "/conversations/{id}": "DELETE - Delete conversation"
        },
        "contact": {
            "phone": PRIMARY_PHONE,
            "emergency": EMERGENCY_PHONE,
            "email": EMAIL
        }
    }

@app.get("/health")
async def health():
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "uptime": "active",
        "version": API_VERSION,
        "organization": ORGANIZATION_NAME
    }

@app.get("/config")
async def get_config():
    """Get public chatbot configuration - Frontend loads everything from here"""
    return {
        "chatbot_name": CHATBOT_NAME,
        "organization_name": ORGANIZATION_NAME,
        "version": API_VERSION,
        "contact": {
            "phone": PRIMARY_PHONE,
            "emergency": EMERGENCY_PHONE,
            "email": EMAIL
        },
        "branding": {
            "primary_color": PRIMARY_COLOR,
            "success_color": SUCCESS_COLOR,
            "error_color": ERROR_COLOR
        },
        "ui": {
            "bot_avatar_text": BOT_AVATAR_TEXT,
            "user_avatar_text": USER_AVATAR_TEXT,
            "status_text": STATUS_TEXT,
            "welcome_message": WELCOME_MESSAGE_TEMPLATE.format(org_name=ORGANIZATION_NAME),
            "footer_text": FOOTER_TEXT_TEMPLATE.format(org_name=ORGANIZATION_NAME),
            "widget_width": WIDGET_WIDTH,
            "widget_height": WIDGET_HEIGHT
        },
        "features": {
            "categories": list(KNOWLEDGE_BASE.keys()),
            "total_categories": len(KNOWLEDGE_BASE),
            "has_emergency_support": len(EMERGENCY_KEYWORDS) > 0 if 'EMERGENCY_KEYWORDS' in dir() else False,
            "enable_feedback": ENABLE_FEEDBACK_BUTTONS,
            "enable_confidence": ENABLE_CONFIDENCE_SCORE
        },
        "timestamp": datetime.now().isoformat()
    }

@app.get("/stats")
async def get_stats():
    """Get chatbot usage statistics"""
    # Get basic stats
    basic_stats = {
        "total_conversations": len(conversations),
        "total_messages": sum(len(conv) for conv in conversations.values()),
        "active_conversations": len([c for c in conversations.values() if len(c) > 0]),
        "categories_available": len(KNOWLEDGE_BASE),
        "timestamp": datetime.now().isoformat()
    }
    
    # Add analytics if available
    try:
        analytics = ChatLogger.get_analytics()
        basic_stats.update({"today_analytics": analytics})
    except:
        pass
    
    return basic_stats

@app.get("/analytics")
async def get_analytics():
    """Get detailed analytics"""
    try:
        return ChatLogger.get_analytics()
    except Exception as e:
        return {
            "error": "Analytics not available",
            "message": str(e)
        }

@app.get("/categories")
async def get_categories():
    """Get all available knowledge categories"""
    return {
        "categories": list(KNOWLEDGE_BASE.keys()),
        "total": len(KNOWLEDGE_BASE),
        "description": "Available knowledge categories",
        "timestamp": datetime.now().isoformat()
    }

@app.post("/chat", response_model=ChatResponse)
async def chat(chat_request: ChatRequest, request: Request):
    # Rate limiting
    client_ip = request.client.host if request.client else "unknown"
    
    if not rate_limiter.is_allowed(client_ip):
        retry_after = rate_limiter.get_retry_after(client_ip)
        raise HTTPException(
            status_code=429,
            detail=f"Too many requests. Please try again in {retry_after} seconds."
        )
    
    if not chat_request.message or chat_request.message.strip() == "":
        raise HTTPException(status_code=400, detail="Message cannot be empty")
    
    conversation_id = chat_request.conversation_id or f"conv_{datetime.now().timestamp()}"
    
    if conversation_id not in conversations:
        conversations[conversation_id] = []
    
    # Limit conversation length
    if len(conversations[conversation_id]) >= MAX_CONVERSATION_LENGTH:
        conversations[conversation_id] = conversations[conversation_id][-50:]
    
    user_message = {
        "text": chat_request.message,
        "sender": "user",
        "timestamp": datetime.now().isoformat(),
        "category": None
    }
    conversations[conversation_id].append(user_message)
    
    bot_response_text, category, confidence = get_bot_response(chat_request.message)
    
    bot_message = {
        "text": bot_response_text,
        "sender": "bot",
        "timestamp": datetime.now().isoformat(),
        "category": category
    }
    conversations[conversation_id].append(bot_message)
    
    # Log interaction for analytics
    try:
        ChatLogger.log_interaction(
            user_message=chat_request.message,
            bot_response=bot_response_text,
            category=category,
            confidence=confidence,
            conversation_id=conversation_id
        )
    except Exception as e:
        print(f"Logging error: {e}")
    
    return ChatResponse(
        response=bot_response_text,
        conversation_id=conversation_id,
        timestamp=datetime.now().isoformat(),
        category=category,
        confidence=confidence
    )

@app.get("/conversations/{conversation_id}")
async def get_conversation(conversation_id: str):
    if conversation_id not in conversations:
        raise HTTPException(status_code=404, detail="Conversation not found")
    return {"conversation_id": conversation_id, "messages": conversations[conversation_id]}

@app.delete("/conversations/{conversation_id}")
async def delete_conversation(conversation_id: str):
    if conversation_id in conversations:
        del conversations[conversation_id]
        return {"message": "Conversation deleted"}
    raise HTTPException(status_code=404, detail="Conversation not found")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)

