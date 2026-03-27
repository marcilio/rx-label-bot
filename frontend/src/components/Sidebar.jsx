import { Plus, Trash2, MessageSquare, PlusCircle, LogOut, User } from 'lucide-react';
import { formatDistanceToNow } from 'date-fns';

const Sidebar = ({ sessions, activeSessionId, onSelectSession, onNewSession, onDeleteSession, user, onLogout }) => {
  return (
    <aside className="sidebar glass-panel">
      <div className="sidebar-header">
        <button onClick={onNewSession} className="btn-new-session">
          <PlusCircle size={20} />
          <span>New Session</span>
        </button>
      </div>
      
      <div className="sessions-list">
        {sessions.map((session) => (
          <div 
            key={session.id} 
            className={`session-item ${activeSessionId === session.id ? 'active' : ''}`}
            onClick={() => onSelectSession(session.id)}
          >
            <div className="session-icon">
              <MessageSquare size={16} />
            </div>
            <div className="session-info">
              <div className="session-title">{session.title || 'Untitled Session'}</div>
              <div className="session-date">{formatDistanceToNow(new Date(session.createdAt))} ago</div>
            </div>
            <button 
              className="btn-delete-session" 
              onClick={(e) => {
                e.stopPropagation();
                onDeleteSession(session.id);
              }}
            >
              <Trash2 size={14} />
            </button>
          </div>
        ))}
      </div>

      <div className="sidebar-footer">
        <div className="user-info">
          <div className="user-avatar">
            <User size={16} />
          </div>
          <div className="user-details">
            <div className="user-name">{user?.email || user?.name || 'Pharmacologist'}</div>
            <button onClick={onLogout} className="btn-logout">
              <LogOut size={14} />
              <span>Logout</span>
            </button>
          </div>
        </div>
      </div>
    </aside>
  );
};

export default Sidebar;
