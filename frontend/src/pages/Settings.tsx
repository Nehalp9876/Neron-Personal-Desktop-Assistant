import { useEffect, useState } from 'react'
import Header from '../components/Header'
import { getHealth, getTools } from '../services/api'
import type { ToolInfo } from '../types'

export default function Settings() {
  const [health, setHealth] = useState(false)
  const [tools, setTools] = useState<ToolInfo[]>([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const load = async () => {
      const healthy = await getHealth()
      setHealth(healthy)
      if (healthy) {
        const toolList = await getTools()
        setTools(toolList)
      }
      setLoading(false)
    }
    load()
  }, [])

  return (
    <div className="page settings-page">
      <Header title="Settings" subtitle="Configure Neron" />

      <div className="settings-section">
        <h2>Backend Status</h2>
        <div className={`backend-status ${health ? 'healthy' : 'unhealthy'}`}>
          {loading
            ? 'Checking backend...'
            : health
              ? '✅ Backend is connected'
              : '❌ Backend is offline — start it with scripts/run_backend.bat'}
        </div>
      </div>

      <div className="settings-section">
        <h2>Registered Tools ({tools.length})</h2>
        {tools.length === 0 ? (
          <p className="muted">
            {health
              ? 'No tools registered.'
              : 'Tools will appear here once the backend is running.'}
          </p>
        ) : (
          <div className="tools-list">
            {tools.map((tool) => (
              <div key={tool.name} className="tool-card">
                <div className="tool-name">{tool.name}</div>
                <div className="tool-desc">{tool.description}</div>
              </div>
            ))}
          </div>
        )}
      </div>

      <div className="settings-section">
        <h2>Environment</h2>
        <p className="muted">
          API keys are configured in the <code>.env</code> file at the project root.
          Supported providers: Gemini, OpenRouter, Groq.
        </p>
      </div>
    </div>
  )
}

