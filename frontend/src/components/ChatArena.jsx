import React, { useState, useEffect, useRef } from 'react';
import ReactMarkdown from 'react-markdown';
import { Send, User, Bot, Loader2, MessageCircle } from 'lucide-react';

const ChatArena = ({ messages, activeSessionId, isLoading, currentStreamingText, onSendMessage }) => {
  const [inputValue, setInputValue] = useState('');
  const scrollRef = useRef(null);

  useEffect(() => {
    if (scrollRef.current) {
      scrollRef.current.scrollTop = scrollRef.current.scrollHeight;
    }
  }, [messages, currentStreamingText]);

  const handleSubmit = (e) => {
    e.preventDefault();
    if (!inputValue.trim() || isLoading) return;
    onSendMessage(inputValue);
    setInputValue('');
  };

  const handleKeyDown = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      handleSubmit(e);
    }
  };

  if (!activeSessionId) {
    return (
      <div className="empty-state">
        <MessageCircle size={80} className="icon" />
        <div className="empty-text">
          <h3>Welcome to FDAtlas</h3>
          <p>Select or create a new session from the sidebar to start your clinical research.</p>
        </div>
      </div>
    );
  }

  return (
    <>
      <div className="chat-arena" ref={scrollRef}>
        {messages.map((msg, idx) => (
          <div key={idx} className={`message ${msg.role}`}>
            <div className="message-avatar">
              {msg.role === 'user' ? <User size={18} /> : <Bot size={18} />}
            </div>
            <div className="message-content">
              <ReactMarkdown>{msg.content}</ReactMarkdown>
            </div>
          </div>
        ))}
        
        {currentStreamingText && (
          <div className="message agent">
            <div className="message-avatar">
              <Bot size={18} />
            </div>
            <div className="message-content">
              <ReactMarkdown>{currentStreamingText}</ReactMarkdown>
            </div>
          </div>
        )}
        
        {isLoading && !currentStreamingText && (
          <div className="message agent">
            <div className="message-avatar">
              <Loader2 size={18} className="animate-spin" />
            </div>
            <div className="message-content">
              <div className="typing-indicator">Analyzing drug labels...</div>
            </div>
          </div>
        )}
      </div>

      <div className="chat-footer">
        <form className="input-container" onSubmit={handleSubmit}>
          <textarea 
            placeholder="Ask anything about FDA Drug Labels..."
            rows={1}
            value={inputValue}
            onChange={(e) => setInputValue(e.target.value)}
            onKeyDown={handleKeyDown}
          />
          <button type="submit" className="btn-submit" disabled={!inputValue.trim() || isLoading}>
            <Send size={18} />
          </button>
        </form>
        {activeSessionId && (
          <div className="session-indicator">
            Session ID: {activeSessionId.substring(0, 6)}
          </div>
        )}
      </div>
    </>
  );
};

export default ChatArena;
