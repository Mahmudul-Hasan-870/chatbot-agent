"""
Advanced Logging System
Tracks all chatbot interactions for analytics and improvements
"""

import json
from datetime import datetime
from pathlib import Path

# Create logs directory if it doesn't exist
LOGS_DIR = Path("logs")
LOGS_DIR.mkdir(exist_ok=True)

class ChatLogger:
    """Logger for chatbot interactions"""
    
    @staticmethod
    def log_interaction(user_message: str, bot_response: str, category: str, confidence: float, conversation_id: str):
        """
        Log chat interaction
        
        Args:
            user_message: User's input
            bot_response: Bot's response
            category: Response category
            confidence: Confidence score
            conversation_id: Conversation ID
        """
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "conversation_id": conversation_id,
            "user_message": user_message,
            "bot_response": bot_response[:100],  # First 100 chars
            "category": category,
            "confidence": confidence
        }
        
        # Log to daily file
        log_file = LOGS_DIR / f"chat_log_{datetime.now().strftime('%Y-%m-%d')}.jsonl"
        
        with open(log_file, 'a', encoding='utf-8') as f:
            f.write(json.dumps(log_entry) + '\n')
    
    @staticmethod
    def log_error(error: str, context: dict):
        """
        Log errors
        
        Args:
            error: Error message
            context: Error context
        """
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "type": "error",
            "error": str(error),
            "context": context
        }
        
        error_file = LOGS_DIR / "errors.jsonl"
        
        with open(error_file, 'a', encoding='utf-8') as f:
            f.write(json.dumps(log_entry) + '\n')
    
    @staticmethod
    def get_analytics():
        """
        Get basic analytics from logs
        
        Returns:
            dict: Analytics data
        """
        today_log = LOGS_DIR / f"chat_log_{datetime.now().strftime('%Y-%m-%d')}.jsonl"
        
        if not today_log.exists():
            return {
                "total_interactions": 0,
                "categories": {},
                "average_confidence": 0
            }
        
        total = 0
        categories = {}
        confidences = []
        
        with open(today_log, 'r', encoding='utf-8') as f:
            for line in f:
                try:
                    data = json.loads(line)
                    total += 1
                    category = data.get('category', 'unknown')
                    categories[category] = categories.get(category, 0) + 1
                    confidences.append(data.get('confidence', 0))
                except:
                    pass
        
        return {
            "total_interactions_today": total,
            "categories": categories,
            "average_confidence": sum(confidences) / len(confidences) if confidences else 0,
            "date": datetime.now().strftime('%Y-%m-%d')
        }

