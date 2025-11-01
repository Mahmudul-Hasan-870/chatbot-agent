"""
Universal AI Chatbot - Knowledge Base Template
Simply edit the content below to customize for ANY business or domain
(Hospital, E-commerce, Education, Restaurant, Real Estate, etc.)
"""

# ============================================
# KNOWLEDGE BASE CONFIGURATION
# Edit the content below for your business
# ============================================

KNOWLEDGE_BASE = {
    
    # Category 1: Greetings
    "greetings": {
        "keywords": [
            "hello", "hi", "hey", "greetings", "good morning", 
            "good afternoon", "good evening", "start"
        ],
        "responses": [
            "Hello! Welcome to General Hospital & Medical Center.\n\nI'm your AI healthcare assistant, available 24/7 to help you with:\n\n- Appointment Scheduling\n- Department Information\n- Doctor Consultations\n- Emergency Services\n- Medical Services\n- Insurance & Billing\n\nHow can I assist you today?",
            "Hi there! Welcome to our hospital! I'm here to help you with:\n\n- Booking appointments\n- Finding specialists\n- Learning about departments\n- Emergency information\n- Lab tests & diagnostics\n- General healthcare queries\n\nWhat would you like to know?",
            "Greetings! I'm your hospital AI assistant. I can help you:\n\n1. Schedule medical appointments\n2. Connect with doctors\n3. Learn about our services\n4. Get emergency guidance\n5. Answer health questions\n\nHow may I assist you?",
        ]
    },
    
    # Category 2: Main Service/Product 1
    "appointment": {
        "keywords": [
            "appointment", "schedule", "booking", "book", "reserve",
            "consultation", "visit", "meet doctor", "see doctor",
            "checkup", "check-up", "examination"
        ],
        "responses": [
            "Appointment Scheduling\n\nI'd be happy to help you book an appointment!\n\nBooking Options:\n- Online booking (24/7)\n- Phone: (555) 123-4567\n- Visit reception desk\n\nWe Need:\n- Your preferred date & time\n- Department or doctor name\n- Type of consultation (general/specialist/follow-up)\n- Patient contact information\n\nWhich department would you like to visit?",
            "Schedule Your Visit\n\nOur appointment system offers:\n\n1. Same-day appointments (based on availability)\n2. Advance bookings (up to 3 months)\n3. Follow-up consultations\n4. Specialist referrals\n\nAvailable Departments:\n- General Medicine\n- Cardiology\n- Orthopedics\n- Pediatrics\n- And many more\n\nCall (555) 123-4567 to book now!",
        ]
    },
    
    # Category 3: Main Service/Product 2
    "departments": {
        "keywords": [
            "department", "specialty", "ward", "unit", "section",
            "division", "clinic", "center", "facilities"
        ],
        "responses": [
            "Our Specialized Departments\n\nWe offer comprehensive care across:\n\n- Cardiology - Heart care\n- Orthopedics - Bones & joints\n- Pediatrics - Children's health\n- Gynecology - Women's health\n- General Medicine - Primary care\n- Laboratory Services - Diagnostics\n- Pharmacy - 24/7 medications\n- Emergency Care - 24/7\n- Surgery - All procedures\n- Radiology - Imaging services\n\nWhich department interests you?",
            "Medical Specialties Available\n\nComprehensive Healthcare:\n\n1. Cardiology & Cardiac Care\n2. Neurology & Neurosurgery\n3. Oncology (Cancer Treatment)\n4. Orthopedics & Joint Care\n5. Pediatrics & Child Health\n6. Internal Medicine\n7. Surgical Services\n8. Critical Care (ICU/CCU)\n9. Emergency Medicine\n10. Diagnostic Centers\n\nWhat specific department would you like to know about?",
        ]
    },
    
    # Category 4: Staff/Team Information
    "doctors": {
        "keywords": [
            "doctor", "physician", "specialist", "surgeon", "consultant",
            "cardiologist", "neurologist", "pediatrician", "orthopedic",
            "staff", "expert", "medical professional", "find doctor", 
            "best doctor", "experienced doctor"
        ],
        "responses": [
            "Doctor Information\n\nWe have highly qualified medical professionals across all specialties.\n\nOur Medical Team:\n- Board-certified specialists\n- Experienced surgeons\n- Dedicated general physicians\n- On-call doctors (24/7 for emergencies)\n\nConsultation Hours:\n- Monday - Saturday: 9 AM - 6 PM\n- Emergency doctors: Available 24/7\n\nTo find the right doctor for you, please tell me:\n• Which specialty do you need?\n• What medical condition are you dealing with?\n\nI'll help you connect with the best specialist for your needs.\n\nCall (555) 123-4567 for doctor appointments.",
        ]
    },
    
    # Category 5: Emergency/Priority Service
    "emergency": {
        "keywords": [
            "emergency", "urgent", "critical", "ambulance", "trauma",
            "accident", "crisis", "immediate", "911", "help now",
            "serious", "life threatening"
        ],
        "responses": [
            "EMERGENCY SERVICES - 24/7\n\nFOR IMMEDIATE HELP:\n\nCALL 911 NOW\nER Hotline: (555) 911-HELP\n\nOur Emergency Department:\n- Open 24/7\n- Advanced trauma care\n- Critical care units\n- Emergency surgery\n- Ambulance services\n- Rapid response teams\n\nDon't wait - seek immediate help for life-threatening conditions!\n\nLocation: Main Hospital Building, Ground Floor",
        ]
    },
    
    # Category 6: Services/Features
    "services": {
        "keywords": [
            "service", "facility", "treatment", "procedure", "care",
            "offer", "provide", "available", "what do you have",
            "medical services", "healthcare"
        ],
        "responses": [
            "Our Hospital Services\n\nWe provide comprehensive healthcare:\n\n- Outpatient Consultations\n- Inpatient Care\n- Surgical Procedures\n- Diagnostic Tests (X-Ray, MRI, CT)\n- Laboratory Services\n- Pharmacy (24/7)\n- Emergency Care\n- ICU/CCU\n- Maternity Services\n- Rehabilitation\n\nWhat service interests you?",
        ]
    },
    
    # Category 7: Pricing/Payment
    "insurance": {
        "keywords": [
            "insurance", "payment", "cost", "price", "bill", "charge",
            "fee", "coverage", "claim", "medicaid", "medicare",
            "affordable", "expense"
        ],
        "responses": [
            "Insurance & Payment Information\n\nWe accept most major insurance plans:\n- Medicare\n- Medicaid\n- Blue Cross Blue Shield\n- Aetna\n- Cigna\n- UnitedHealthcare\n\nFor uninsured patients:\n- Payment plans available\n- Financial assistance programs\n- Transparent pricing\n\nContact billing: (555) 123-4570\n\nWhat payment questions do you have?",
        ]
    },
    
    # Category 8: Operating Hours/Availability
    "visiting_hours": {
        "keywords": [
            "visit", "visiting hours", "visitor", "family", "see patient",
            "when can i visit", "visitation", "timing", "hours", "open", "close"
        ],
        "responses": [
            "Visiting Hours\n\nGeneral Wards:\n- Morning: 11 AM - 1 PM\n- Evening: 4 PM - 7 PM\n\nICU/CCU:\n- 11 AM & 5 PM (30 minutes each)\n- Maximum 2 visitors\n\nMaternity Ward:\n- 2 PM - 8 PM daily\n\nPediatric Ward:\n- Parents: 24/7\n- Other visitors: 3 PM - 7 PM\n\nPlease bring valid ID and follow hospital protocols.",
        ]
    },
    
    # Category 9: Additional Service 1
    "lab_tests": {
        "keywords": [
            "test", "lab", "laboratory", "blood test", "diagnostic",
            "xray", "mri", "ct scan", "ultrasound", "pathology",
            "radiology", "imaging", "scan", "report"
        ],
        "responses": [
            "Diagnostic Services\n\nOur lab offers:\n\n1. Laboratory Tests\n   - Blood, Urine, Biochemistry\n   - Microbiology\n\n2. Radiology\n   - X-Ray, CT Scan, MRI\n   - Ultrasound\n\n3. Cardiology Tests\n   - ECG, Echo, Stress Tests\n\nHours: 7 AM - 7 PM (some 24/7)\nReports: Ready in 24-48 hours\n\nBook tests: (555) 123-4568",
        ]
    },
    
    # Category 10: Additional Service 2
    "pharmacy": {
        "keywords": [
            "pharmacy", "medicine", "drug", "prescription", "medication",
            "pills", "tablets", "dosage", "refill", "chemist"
        ],
        "responses": [
            "Pharmacy Services - 24/7\n\nOur pharmacy provides:\n\n- Prescription medications\n- Over-the-counter drugs\n- Medical supplies\n- Prescription refills\n- Medication counseling\n\nFeatures:\n• 24/7 availability\n• Insurance accepted\n• Home delivery (seniors)\n• Quality guaranteed\n\nContact: (555) 123-4569\nLocation: Ground Floor, Main Building",
        ]
    },
    
    # Category 11: Location/Contact
    "location_contact": {
        "keywords": [
            "location", "address", "where", "direction", "contact", "phone",
            "email", "reach", "call", "find", "map", "how to reach"
        ],
        "responses": [
            "Hospital Location & Contact\n\nAddress:\n123 Medical Center Drive\nHealthcare City, State 12345\n\nContact Numbers:\n- Main: (555) 123-4567\n- Emergency: 911 or (555) 911-HELP\n- Email: info@hospital.com\n\nOperating Hours:\n- Emergency: 24/7\n- Outpatient: 8 AM - 8 PM\n\nEasy parking available.\nAccessible by public transport.",
        ]
    },
    
    # Category 12: Gratitude
    "thanks": {
        "keywords": [
            "thanks", "thank you", "appreciate", "grateful", "thx", "thank", "thanx"
        ],
        "responses": [
            "You're very welcome! I'm glad I could help.\n\nYour health and well-being are our top priorities. If you have any more questions about:\n- Appointments\n- Medical services\n- Departments\n- Or anything else\n\nFeel free to ask anytime. I'm here 24/7 for you.\n\nStay healthy and take care!",
            "My pleasure! That's what I'm here for.\n\nRemember, I'm available around the clock to assist you with:\n- Scheduling appointments\n- Finding the right doctors\n- Understanding our services\n- Emergency guidance\n- Any healthcare questions\n\nDon't hesitate to reach out whenever you need help. Your health matters to us!\n\nTake care!",
        ]
    },
    
    # Category 13: Farewell
    "goodbye": {
        "keywords": [
            "bye", "goodbye", "see you", "farewell", "take care", "later", "exit", "close"
        ],
        "responses": [
            "Goodbye! It was great talking with you.\n\nRemember:\n- We're available 24/7 for emergencies\n- Call (555) 123-4567 for appointments\n- Visit our ER anytime for urgent care\n\nI'm always here if you need me. Feel free to return with any questions.\n\nStay healthy and take care of yourself!",
            "Farewell! Thank you for reaching out to us today.\n\nBefore you go, remember:\n• Emergency services: 911 or (555) 911-HELP\n• Appointments: (555) 123-4567\n• I'm here 24/7 whenever you need help\n\nYour health is important to us. Don't hesitate to come back if you have questions.\n\nWishing you good health!",
        ]
    }
}

# ============================================
# EMERGENCY KEYWORDS (Optional)
# Leave empty [] if your business doesn't have emergencies
# ============================================

EMERGENCY_KEYWORDS = [
    "emergency", "urgent", "help now", "critical", "serious",
    "heart attack", "stroke", "accident", "bleeding", "unconscious",
    "can't breathe", "severe pain", "dying", "collapsed", "chest pain"
]

# ============================================
# CONVERSATION CONTEXT (Don't change)
# ============================================

CONVERSATION_CONTEXT = {
    "positive_feedback": ["great", "good", "excellent", "perfect", "awesome", "nice", "helpful"],
    "negative_feedback": ["bad", "not helpful", "wrong", "incorrect", "useless"],
    "confusion": ["confused", "don't understand", "unclear", "what do you mean"],
    "gratitude": ["thanks", "thank you", "appreciate", "grateful"]
}

# ============================================
# HELPER FUNCTIONS (Don't change)
# ============================================

def is_emergency(message: str) -> bool:
    """
    Check if the message contains emergency keywords
    
    Args:
        message: User's message text
        
    Returns:
        bool: True if emergency keywords detected
    """
    if not EMERGENCY_KEYWORDS:
        return False
    message_lower = message.lower()
    return any(keyword in message_lower for keyword in EMERGENCY_KEYWORDS)


def detect_sentiment(message: str) -> str:
    """
    Detect user sentiment from message
    
    Args:
        message: User's message text
        
    Returns:
        str: Sentiment type (positive, negative, confused, grateful, neutral)
    """
    message_lower = message.lower()
    
    if any(word in message_lower for word in CONVERSATION_CONTEXT["gratitude"]):
        return "grateful"
    elif any(word in message_lower for word in CONVERSATION_CONTEXT["positive_feedback"]):
        return "positive"
    elif any(word in message_lower for word in CONVERSATION_CONTEXT["negative_feedback"]):
        return "negative"
    elif any(word in message_lower for word in CONVERSATION_CONTEXT["confusion"]):
        return "confused"
    else:
        return "neutral"
