"""
Chatbot Configuration File
Edit this file to customize the chatbot for your business
All changes will automatically reflect in frontend and backend
"""

# ============================================
# BASIC CONFIGURATION
# ============================================

# Chatbot name (shows in chat header)
CHATBOT_NAME = "Hospital AI Assistant"

# Organization name (shows in footer and welcome message)
ORGANIZATION_NAME = "General Hospital & Medical Center"

# Description
CHATBOT_DESCRIPTION = "Professional AI-powered healthcare assistant for hospital operations and patient support"

# API Configuration
API_VERSION = "2.0.0"
API_TITLE = "Hospital Management AI Chatbot API"

# Contact Information
PRIMARY_PHONE = "(555) 123-4567"
EMERGENCY_PHONE = "911 or (555) 911-HELP"
EMAIL = "info@hospital.com"
WEBSITE = "www.hospital.com"
ADDRESS = "123 Medical Center Drive, Healthcare City, State 12345"

# ============================================
# UI CUSTOMIZATION
# ============================================

# Primary brand color (hex color code)
PRIMARY_COLOR = "#4F46E5"  # Purple-blue

# Secondary color
SECONDARY_COLOR = "#10B981"  # Green

# Success color
SUCCESS_COLOR = "#10B981"  # Green

# Error color
ERROR_COLOR = "#EF4444"  # Red

# Avatar text
BOT_AVATAR_TEXT = "AI"
USER_AVATAR_TEXT = "YOU"

# Chat header status text
STATUS_TEXT = "Online 24/7"

# Welcome message (will be formatted with organization name)
WELCOME_MESSAGE_TEMPLATE = "Welcome to {org_name}!\n\nI'm your AI assistant, available 24/7 to help you.\n\nFeel free to ask me anything!\n\nHow may I assist you today?"

# Footer text template
FOOTER_TEXT_TEMPLATE = "{org_name}"

# ============================================
# WIDGET CONFIGURATION
# ============================================

# Widget position (bottom-right, bottom-left, top-right, top-left)
WIDGET_POSITION = "bottom-right"

# Widget size (in pixels)
WIDGET_WIDTH = 400
WIDGET_HEIGHT = 600

# Floating button size (in pixels)
BUTTON_SIZE = 60

# ============================================
# FEATURE TOGGLES
# ============================================

# Enable/disable features
ENABLE_FEEDBACK_BUTTONS = True
ENABLE_SUGGESTED_QUESTIONS = True
ENABLE_CONFIDENCE_SCORE = False  # Hide confidence percentage
ENABLE_TIMESTAMPS = True
ENABLE_CONVERSATION_HISTORY = True
ENABLE_ANALYTICS = True
ENABLE_LOGGING = True
ENABLE_RATE_LIMITING = True

# ============================================
# API SETTINGS
# ============================================

# CORS allowed origins (for production, specify your domains)
ALLOWED_ORIGINS = ["*"]  # Change to ["https://yourdomain.com"] for production

# Rate limiting (requests per minute per IP)
RATE_LIMIT_REQUESTS = 60
RATE_LIMIT_WINDOW = 60  # seconds

# ============================================
# ADDITIONAL SETTINGS
# ============================================

# Maximum messages to keep in conversation history
MAX_CONVERSATION_LENGTH = 100

# Confidence threshold for responses (0.0 to 1.0)
CONFIDENCE_THRESHOLD = 0.3

# Enable debug mode
DEBUG_MODE = False
