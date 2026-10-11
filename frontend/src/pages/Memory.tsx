import { useState } from 'react'
import Header from '../components/Header'

interface MemoryEntry {
  id: string
  type: 'conversation' | 'preference' | 'context'
  content: string
  timestamp: number
}

const SAMPLE_ENTRIES: MemoryEntry[] = [
  {
    id: '1',
    type: 'preference',
    content: 'User prefers dark mode and English responses',
    timestamp: Date.now() - 86400000 * 2,
  },
  {
    id: '2',
    type: 'context',
    content: 'User works primarily with Python and TypeScript projects',
    timestamp: Date.now() - 86400000,
  },
  {
    id: '3',
    type: 'conversation',
    content: 'Asked to open Chrome and search for weather',
    timestamp: Date.now() - 3600000,
  },
]

export default function Memory() {
  const [entries] = useState<MemoryEntry[]>(SAMPLE_ENTRIES)
  const [filter, setFilter] = useState<'all' | MemoryEntry['type']>('all')

  const filtered = filter === 'all' ? entries : entries.filter((e) => e.type === filter)

  const typeLabels: Record<MemoryEntry['type'], string> = {
    conversation: '💬 Conversation',
    preference: '⭐ Preference',
    context: '📝 Context',
  }

  return (
    <div className="page memory-page">
      <Header title="Memory" subtitle="What Neron remembers" />

      <div className="memory-filters">
        {(['all', 'conversation', 'preference', 'context'] as const).map((f) => (
          <button
            key={f}
            className={`filter-btn ${filter === f ? 'active' : ''}`}
            onClick={() => setFilter(f)}
          >
            {f === 'all' ? 'All' : typeLabels[f]}
          </button>
        ))}
      </div>

      <div className="memory-list">
        {filtered.length === 0 ? (
          <p className="muted">No memory entries found.</p>
        ) : (
          filtered.map((entry) => (
            <div key={entry.id} className="memory-card">
              <div className="memory-card-header">
                <span className="memory-type">{typeLabels[entry.type]}</span>
                <span className="memory-time">
                  {new Date(entry.timestamp).toLocaleDateString()}
                </span>
              </div>
              <p className="memory-content">{entry.content}</p>
            </div>
          ))
        )}
      </div>
    </div>
  )
}

