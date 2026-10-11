import { Link } from 'react-router-dom'

const features = [
  { icon: '🗣️', title: 'Voice Control', desc: 'Talk to Neron naturally using speech recognition' },
  { icon: '🧠', title: 'Task Planning', desc: 'Complex tasks broken down into executable steps' },
  { icon: '🧩', title: 'Plugin System', desc: 'Extend Neron with powerful desktop plugins' },
  { icon: '💾', title: 'Memory', desc: 'Remembers conversations and learns your preferences' },
]

export default function Home() {
  return (
    <div className="page home-page">
      <div className="hero">
        <h1 className="hero-title">
          Welcome to <span className="accent">Neron</span>
        </h1>
        <p className="hero-subtitle">
          Your intelligent desktop assistant. Control apps, search the web,
          manage files, and automate tasks — all with natural language.
        </p>
        <div className="hero-actions">
          <Link to="/chat" className="btn btn-primary">
            Start Chatting
          </Link>
          <Link to="/settings" className="btn btn-secondary">
            Configure
          </Link>
        </div>
      </div>

      <div className="features-grid">
        {features.map((feature) => (
          <div key={feature.title} className="feature-card">
            <div className="feature-icon">{feature.icon}</div>
            <h3>{feature.title}</h3>
            <p>{feature.desc}</p>
          </div>
        ))}
      </div>
    </div>
  )
}

