import React, { useState, useRef, useEffect } from 'react';
import axios from 'axios';
import './App.css';

const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

function App() {
  const [messages, setMessages] = useState([]);
  const [inputMessage, setInputMessage] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [conversationId, setConversationId] = useState(null);
  const [stats, setStats] = useState(null);
  const [isOpen, setIsOpen] = useState(false);
  const [feedback, setFeedback] = useState({});
  const [config, setConfig] = useState(null);
  const [categories, setCategories] = useState([]);
  const messagesEndRef = useRef(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  useEffect(() => {
    fetchConfig();
    fetchCategories();
    fetchStats();
  }, []);

  const fetchConfig = async () => {
    try {
      const response = await axios.get(`${API_URL}/config`);
      setConfig(response.data);
      
      // Apply colors dynamically
      if (response.data.branding) {
        if (response.data.branding.primary_color) {
          document.documentElement.style.setProperty('--primary-color', response.data.branding.primary_color);
        }
        if (response.data.branding.success_color) {
          document.documentElement.style.setProperty('--success-color', response.data.branding.success_color);
        }
        if (response.data.branding.error_color) {
          document.documentElement.style.setProperty('--error-color', response.data.branding.error_color);
        }
      }
      
      // Apply widget size dynamically
      if (response.data.ui) {
        if (response.data.ui.widget_width) {
          document.documentElement.style.setProperty('--widget-width', response.data.ui.widget_width + 'px');
        }
        if (response.data.ui.widget_height) {
          document.documentElement.style.setProperty('--widget-height', response.data.ui.widget_height + 'px');
        }
      }
      
      // Set welcome message from backend config
      const welcomeMessage = response.data.ui?.welcome_message || 
        `Welcome to ${response.data.organization_name || 'our service'}!\n\nI'm your AI assistant. How can I help you today?`;
      
      setMessages([
        {
          text: welcomeMessage,
          sender: 'bot',
          timestamp: new Date().toISOString(),
          category: 'greetings'
        }
      ]);
    } catch (error) {
      console.error('Error fetching config:', error);
      // Fallback welcome message
      setMessages([
        {
          text: 'Welcome! I\'m your AI assistant. How can I help you today?',
          sender: 'bot',
          timestamp: new Date().toISOString(),
          category: 'greetings'
        }
      ]);
    }
  };

  const fetchCategories = async () => {
    try {
      const response = await axios.get(`${API_URL}/categories`);
      setCategories(response.data.categories || []);
    } catch (error) {
      console.error('Error fetching categories:', error);
    }
  };

  const fetchStats = async () => {
    try {
      const response = await axios.get(`${API_URL}/stats`);
      setStats(response.data);
    } catch (error) {
      console.error('Error fetching stats:', error);
    }
  };

  const formatResponse = (text) => {
    // Format phone numbers
    text = text.replace(/\((\d{3})\) (\d{3})-(\d{4})/g, '<span class="phone-number">($1) $2-$3</span>');
    
    // Format email addresses
    text = text.replace(/([a-zA-Z0-9._-]+@[a-zA-Z0-9._-]+\.[a-zA-Z0-9_-]+)/gi, '<span class="contact-info">$1</span>');
    
    // Format numbered lists
    text = text.replace(/(\d+\))/g, '<strong>$1</strong>');
    
    // Format section headers (text ending with :)
    text = text.replace(/^(.+:)$/gm, '<span class="section-title">$1</span>');
    
    // Format emergency indicators
    text = text.replace(/(🚨|⚠️|⚡|🚑)/g, '<strong>$1</strong>');
    
    return text;
  };

  const sendMessage = async (e) => {
    if (e) {
      e.preventDefault();
      e.stopPropagation();
    }
    
    if (!inputMessage.trim()) return;

    const userMessage = {
      text: inputMessage,
      sender: 'user',
      timestamp: new Date().toISOString()
    };

    setMessages(prev => [...prev, userMessage]);
    setInputMessage('');
    setIsLoading(true);

    try {
      const response = await axios.post(`${API_URL}/chat`, {
        message: inputMessage,
        conversation_id: conversationId
      });

      const botMessage = {
        text: response.data.response,
        sender: 'bot',
        timestamp: response.data.timestamp,
        category: response.data.category,
        confidence: response.data.confidence
      };

      setMessages(prev => [...prev, botMessage]);
      
      if (!conversationId) {
        setConversationId(response.data.conversation_id);
      }
      
      fetchStats();
    } catch (error) {
      const errorMessage = {
        text: 'I apologize for the inconvenience.\n\nFor immediate assistance:\n\n- Helpline: (555) 123-4567\n- Visit Hospital Reception\n- Emergency: 911 or (555) 911-HELP',
        sender: 'bot',
        timestamp: new Date().toISOString(),
        category: 'error'
      };
      setMessages(prev => [...prev, errorMessage]);
      console.error('Error sending message:', error);
    } finally {
      setIsLoading(false);
    }
  };

  const clearChat = () => {
    // Use welcome message from backend config
    const welcomeText = config?.ui?.welcome_message || 
      `Welcome to ${config?.organization_name || 'our service'}!\n\nI'm your AI assistant. How can I help you today?`;
    
    setMessages([
      {
        text: welcomeText,
        sender: 'bot',
        timestamp: new Date().toISOString(),
        category: 'greetings'
      }
    ]);
    setConversationId(null);
    setFeedback({});
    fetchStats();
  };

  const formatTime = (timestamp) => {
    const date = new Date(timestamp);
    return date.toLocaleTimeString('en-US', { hour: '2-digit', minute: '2-digit' });
  };

  const getCategoryColor = (category) => {
    const colors = {
      appointment: '#10B981',
      departments: '#3B82F6',
      doctors: '#8B5CF6',
      emergency: '#EF4444',
      services: '#F59E0B',
      insurance: '#06B6D4',
      visiting_hours: '#EC4899',
      lab_tests: '#14B8A6',
      pharmacy: '#6366F1',
      admission: '#F97316',
      maternity: '#FB7185',
      pediatrics: '#A78BFA',
      surgery: '#F43F5E',
      cardiology: '#DC2626',
      orthopedics: '#84CC16',
      general_health: '#10B981',
      location_contact: '#6B7280',
      greetings: '#10B981',
      thanks: '#10B981',
      goodbye: '#6B7280'
    };
    return colors[category] || '#6B7280';
  };

  const getCategoryIcon = (category) => {
    return '';
  };

  // Generate suggested questions dynamically from categories
  const getSuggestedQuestions = () => {
    if (!categories || categories.length === 0) {
      return [
        "How do I book an appointment?",
        "What departments do you have?",
        "Tell me about emergency services",
        "What lab tests are available?",
        "Do you accept insurance?"
      ];
    }
    
    const questionTemplates = {
      appointment: "How do I book an appointment?",
      departments: "What departments do you have?",
      doctors: "Tell me about your doctors",
      emergency: "Tell me about emergency services",
      services: "What services do you offer?",
      insurance: "Do you accept insurance?",
      lab_tests: "What lab tests are available?",
      pharmacy: "Where is the pharmacy?",
      location_contact: "How can I contact you?",
      visiting_hours: "What are the visiting hours?"
    };
    
    const questions = categories
      .filter(cat => questionTemplates[cat])
      .map(cat => questionTemplates[cat])
      .slice(0, 5);
    
    return questions.length > 0 ? questions : [
      "How can you help me?",
      "What services do you offer?",
      "How do I contact you?",
      "Tell me more about your organization"
    ];
  };

  const suggestedQuestions = getSuggestedQuestions();

  const handleSuggestedQuestion = (question) => {
    setInputMessage(question);
    // Auto-focus input after selecting suggestion
    setTimeout(() => {
      const input = document.querySelector('input[type="text"]');
      if (input) input.focus();
    }, 100);
  };

  const handleFeedback = (messageIndex, type) => {
    setFeedback(prev => ({
      ...prev,
      [messageIndex]: type
    }));
  };

  return (
    <div className="app">
      {!isOpen && (
        <button 
          className="chat-trigger" 
          onClick={(e) => {
            e.preventDefault();
            e.stopPropagation();
            setIsOpen(true);
          }}
          type="button"
        >
          <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
            <path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>
          </svg>
          <span className="chat-badge">AI</span>
        </button>
      )}
      
      {isOpen && (
        <div 
          className="chat-overlay" 
          onClick={(e) => {
            e.preventDefault();
            e.stopPropagation();
            setIsOpen(false);
          }}
        ></div>
      )}
      
      {isOpen && (
      <div 
        className="chat-container"
        onClick={(e) => e.stopPropagation()}
      >
        <div className="chat-header">
          <div className="header-left">
            <div className="bot-avatar">
              <div className="avatar-glow"></div>
              <span className="avatar-icon">{config?.ui?.bot_avatar_text || 'AI'}</span>
            </div>
            <div className="header-text">
              <h1>{config?.chatbot_name || 'AI Assistant'}</h1>
              <div className="status-badge">
                <span className="status-dot"></span>
                <span>{config?.ui?.status_text || 'Online'}</span>
              </div>
            </div>
          </div>
          <div className="header-right">
            <button 
              className="refresh-btn" 
              onClick={(e) => {
                e.preventDefault();
                e.stopPropagation();
                clearChat();
              }} 
              title="Refresh Chat"
              type="button"
            >
              <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                <path d="M21.5 2v6h-6M2.5 22v-6h6M2 11.5a10 10 0 0 1 18.8-4.3M22 12.5a10 10 0 0 1-18.8 4.2"/>
              </svg>
            </button>
            <button 
              className="close-btn" 
              onClick={(e) => {
                e.preventDefault();
                e.stopPropagation();
                setIsOpen(false);
              }} 
              title="Close Chat"
              type="button"
            >
              <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                <path d="M18 6L6 18M6 6l12 12"/>
              </svg>
            </button>
          </div>
        </div>

        <div 
          className="messages-container"
          onClick={(e) => e.stopPropagation()}
        >
          {messages.length === 1 && (
            <div className="suggested-questions">
              <p className="suggestions-title">Quick Access</p>
              <div className="suggestions-grid">
                {suggestedQuestions.map((question, index) => (
                  <button
                    key={index}
                    className="suggestion-chip"
                    onClick={(e) => {
                      e.preventDefault();
                      e.stopPropagation();
                      handleSuggestedQuestion(question);
                    }}
                    type="button"
                  >
                    {question}
                  </button>
                ))}
              </div>
            </div>
          )}
          
          {messages.map((message, index) => (
            <div
              key={index}
              className={`message ${message.sender === 'user' ? 'user-message' : 'bot-message'}`}
            >
              {message.sender === 'bot' && (
                <div className="message-avatar">{config?.ui?.bot_avatar_text || 'BOT'}</div>
              )}
              <div className="message-content">
                <p dangerouslySetInnerHTML={{ __html: formatResponse(message.text) }}></p>
                <div className="message-footer">
                  <span className="message-time">{formatTime(message.timestamp)}</span>
                  {message.sender === 'bot' && config?.features?.enable_feedback !== false && (
                    <div className="feedback-buttons">
                      <button 
                        className={`feedback-btn ${feedback[index] === 'up' ? 'active' : ''}`}
                        onClick={(e) => {
                          e.preventDefault();
                          e.stopPropagation();
                          handleFeedback(index, 'up');
                        }}
                        title="Helpful"
                        type="button"
                      >
                        <svg width="14" height="14" viewBox="0 0 24 24" fill={feedback[index] === 'up' ? 'currentColor' : 'none'} stroke="currentColor" strokeWidth="2">
                          <path d="M14 9V5a3 3 0 0 0-3-3l-4 9v11h11.28a2 2 0 0 0 2-1.7l1.38-9a2 2 0 0 0-2-2.3zM7 22H4a2 2 0 0 1-2-2v-7a2 2 0 0 1 2-2h3"/>
                        </svg>
                      </button>
                      <button 
                        className={`feedback-btn ${feedback[index] === 'down' ? 'active' : ''}`}
                        onClick={(e) => {
                          e.preventDefault();
                          e.stopPropagation();
                          handleFeedback(index, 'down');
                        }}
                        title="Not helpful"
                        type="button"
                      >
                        <svg width="14" height="14" viewBox="0 0 24 24" fill={feedback[index] === 'down' ? 'currentColor' : 'none'} stroke="currentColor" strokeWidth="2">
                          <path d="M10 15v4a3 3 0 0 0 3 3l4-9V2H5.72a2 2 0 0 0-2 1.7l-1.38 9a2 2 0 0 0 2 2.3zm7-13h2.67A2.31 2.31 0 0 1 22 4v7a2.31 2.31 0 0 1-2.33 2H17"/>
                        </svg>
                      </button>
                    </div>
                  )}
                  {message.confidence && config?.features?.enable_confidence && (
                    <span className="confidence-badge">
                      {Math.round(message.confidence * 100)}% match
                    </span>
                  )}
                </div>
              </div>
              {message.sender === 'user' && (
                <div className="message-avatar user-avatar">{config?.ui?.user_avatar_text || 'YOU'}</div>
              )}
            </div>
          ))}
          
          {isLoading && (
            <div className="message bot-message">
              <div className="message-avatar">{config?.ui?.bot_avatar_text || 'BOT'}</div>
              <div className="message-content">
                <div className="typing-indicator">
                  <span></span>
                  <span></span>
                  <span></span>
                </div>
              </div>
            </div>
          )}
          <div ref={messagesEndRef} />
        </div>

        <div className="input-section">
          <form 
            className="input-container" 
            onSubmit={sendMessage}
            autoComplete="off"
          >
            <input
              type="text"
              value={inputMessage}
              onChange={(e) => setInputMessage(e.target.value)}
              placeholder="Type your message here..."
              disabled={isLoading}
              autoFocus
              autoComplete="off"
              name="chatMessage"
            />
            <button 
              type="submit" 
              disabled={isLoading || !inputMessage.trim()} 
              className="send-btn"
              onClick={(e) => e.stopPropagation()}
            >
              <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                <path d="M22 2L11 13M22 2l-7 20-4-9-9-4 20-7z"/>
              </svg>
            </button>
          </form>
          <div className="input-footer">
            <span className="footer-text">
              {config?.ui?.footer_text || config?.organization_name || 'Powered by AI'}
              {config?.contact?.phone && config?.features?.enable_feedback !== false && ` • ${config.contact.phone}`}
            </span>
          </div>
        </div>
      </div>
      )}
    </div>
  );
}

export default App;
