import React, { useState, useEffect } from 'react';
import Sidebar from './components/Sidebar';
import ChatArena from './components/ChatArena';
import { Bot, User, Github, Terminal, Calendar } from 'lucide-react';
import './index.css';
import './styles/components.css';

// Using relative paths so the browser naturally attaches the IAP domain cookie
const BASE_URL = import.meta.env.VITE_API_BASE_URL || '';
const API_BASE_URL = `${BASE_URL}/api/v1`;

const AppContent = () => {
  const [user, setUser] = useState(null);
  const [sessions, setSessions] = useState([]);
  const [activeSessionId, setActiveSessionId] = useState(null);
  const [messages, setMessages] = useState([]);
  const [isLoading, setIsLoading] = useState(false);
  const [currentStreamingText, setCurrentStreamingText] = useState('');

  // Fetch IAP Authenticated User on mount
  useEffect(() => {
    const fetchUser = async () => {
      try {
        const res = await fetch(`${API_BASE_URL}/user/me`, { credentials: 'same-origin' });
        if (res.ok) {
          const data = await res.json();
          setUser({ uid: data.email, ...data });
        } else {
          console.error("Failed to authenticate with backend");
        }
      } catch (err) {
        console.error("Network error fetching user:", err);
      }
    };
    fetchUser();
  }, []);

  // Initial session load
  useEffect(() => {
    if (user) {
      fetchSessions().then(() => {
        const lastActiveId = localStorage.getItem('fdatlas_active_session_id');
        if (lastActiveId) {
          handleSelectSession(lastActiveId);
        }
      });
    } else {
      setSessions([]);
      setActiveSessionId(null);
      setMessages([]);
    }
  }, [user]);

  const fetchSessions = async () => {
    try {
      const res = await fetch(`${API_BASE_URL}/apps/app/users/${user.uid}/sessions`, { credentials: 'same-origin' });
      const data = await res.json();
      setSessions(data);
    } catch (err) {
      console.error("Failed to fetch sessions:", err);
    }
  };

  const handleNewSession = async () => {
    try {
      const res = await fetch(`${API_BASE_URL}/apps/app/users/${user.uid}/sessions`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        credentials: 'same-origin',
        body: JSON.stringify({ state: {}, events: [] })
      });
      const data = await res.json();
      setSessions([data, ...sessions]);
      setActiveSessionId(data.id);
      localStorage.setItem('fdatlas_active_session_id', data.id);
      setMessages([]);
    } catch (err) {
      console.error("Failed to create session:", err);
    }
  };

  const handleSelectSession = async (sessionId) => {
    setActiveSessionId(sessionId);
    localStorage.setItem('fdatlas_active_session_id', sessionId);
    
    try {
      const res = await fetch(`${API_BASE_URL}/apps/app/users/${user.uid}/sessions/${sessionId}`, { credentials: 'same-origin' });
      const session = await res.json();
      
      if (session && session.events) {
        const history = session.events
          .filter(e => e.content && e.content.parts && e.content.parts.length > 0)
          .map(e => ({
            role: e.author === 'user' ? 'user' : 'agent',
            content: e.content.parts[0].text
          }));
        setMessages(history);
      } else {
        setMessages([]);
      }
    } catch (err) {
      console.error("Failed to load session history:", err);
      setMessages([]);
    }
  };

  const handleDeleteSession = async (sessionId) => {
    try {
      await fetch(`${API_BASE_URL}/apps/app/users/${user.uid}/sessions/${sessionId}`, {
        method: 'DELETE',
        credentials: 'same-origin'
      });
      setSessions(sessions.filter(s => s.id !== sessionId));
      if (activeSessionId === sessionId) {
        setActiveSessionId(null);
        localStorage.removeItem('fdatlas_active_session_id');
        setMessages([]);
      }
    } catch (err) {
      console.error("Failed to delete session:", err);
    }
  };

  const handleSendMessage = async (text) => {
    const userMsg = { role: 'user', content: text };
    setMessages([...messages, userMsg]);
    setIsLoading(true);
    setCurrentStreamingText('');

    try {
      const response = await fetch(`${API_BASE_URL}/run_sse`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Accept': 'text/event-stream'
        },
        credentials: 'same-origin',
        body: JSON.stringify({
          appName: "app",
          userId: user.uid,
          sessionId: activeSessionId,
          newMessage: {
            role: "user",
            parts: [{ text: text }]
          },
          streaming: true
        })
      });

      if (!response.body) return;

      const reader = response.body.getReader();
      const decoder = new TextDecoder();
      let accumulatedText = '';

      while (true) {
        const { value, done } = await reader.read();
        if (done) break;
        
        const chunk = decoder.decode(value, { stream: true });
        const lines = chunk.split('\n');
        
        for (const line of lines) {
          if (line.startsWith('data: ')) {
            try {
              const eventData = JSON.parse(line.slice(6));
              if (eventData.content && eventData.content.parts) {
                const partText = eventData.content.parts[0].text || "";
                if (eventData.partial) {
                  accumulatedText += partText;
                } else if (!accumulatedText && partText) {
                  accumulatedText = partText;
                }
                setCurrentStreamingText(accumulatedText);
              }
            } catch (e) {
              // Not all lines are valid JSON in all streaming formats
            }
          }
        }
      }

      setMessages(prev => [...prev, { role: 'agent', content: accumulatedText }]);
      setCurrentStreamingText('');
    } catch (err) {
      console.error("Streaming error:", err);
      setMessages(prev => [...prev, { role: 'agent', content: "⚠️ Error connecting to clinical database. Please check your network." }]);
    } finally {
      setIsLoading(false);
    }
  };

  if (!user) {
    return (
      <div className="login-screen empty-state">
        <Bot size={100} color="#3b82f6" />
        <h1>FDAtlas</h1>
        <p>Loading application resources securely via IAP...</p>
      </div>
    );
  }

  return (
    <div className="main-layout">
      <Sidebar 
        sessions={sessions.map(s => ({ id: s.id, title: s.state?.user_query || 'Drug Research', createdAt: s.lastUpdateTime ? s.lastUpdateTime * 1000 : Date.now() }))}
        activeSessionId={activeSessionId}
        onSelectSession={handleSelectSession}
        onNewSession={handleNewSession}
        onDeleteSession={handleDeleteSession}
        user={user}
        onLogout={() => window.location.href = '/_gcp_iap/clear_login_cookie'}
      />
      
      <main className="content-area">
        <header className="header glass-panel">
          <div className="brand">
            <h1>FDAtlas</h1>
            <span>The Intelligent Companion for FDA Clinical Insights</span>
          </div>
        </header>

        <ChatArena 
          messages={messages}
          activeSessionId={activeSessionId}
          isLoading={isLoading}
          currentStreamingText={currentStreamingText}
          onSendMessage={handleSendMessage}
        />

        <footer className="main-footer">
          <span><Terminal size={14} /> marcilio_mendonca</span>
          <span><Calendar size={14} /> 2026-03-18</span>
          <span>v0.1.0-alpha</span>
        </footer>
      </main>
    </div>
  );
};

export default AppContent;
