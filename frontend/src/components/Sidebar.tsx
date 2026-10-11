import { NavLink } from 'react-router-dom'

interface SidebarProps {
  connectionStatus: 'connected' | 'disconnected'
}

export default function Sidebar({ connectionStatus }: SidebarProps) {
  const linkClass = ({ isActive }: { isActive: boolean }) =>
    `sidebar-link ${isActive ? 'active' : ''}`

  return (
    <aside className="sidebar">
      <div className="sidebar-logo">
        <span className="logo-mark">N</span>
        <span className="logo-text">Neron</span>
      </div>

      <nav className="sidebar-nav">
        <NavLink to="/" className={linkClass} end>
          <span className="nav-icon">🏠</span>
          <span>Home</span>
        </NavLink>
        <NavLink to="/chat" className={linkClass}>
          <span className="nav-icon">💬</span>
          <span>Chat</span>
        </NavLink>
        <NavLink to="/memory" className={linkClass}>
          <span className="nav-icon">🧠</span>
          <span>Memory</span>
        </NavLink>
        <NavLink to="/settings" className={linkClass}>
          <span className="nav-icon">⚙️</span>
          <span>Settings</span>
        </NavLink>
      </nav>

      <div className="sidebar-footer">
        <div className={`status-indicator ${connectionStatus}`} />
        <span className="status-text">
          {connectionStatus === 'connected' ? 'Connected' : 'Offline'}
        </span>
      </div>
    </aside>
  )
}

