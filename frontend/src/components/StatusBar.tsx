interface StatusBarProps {
  status: 'connected' | 'disconnected' | 'processing'
  message?: string
}

export default function StatusBar({ status, message }: StatusBarProps) {
  return (
    <div className={`status-bar status-${status}`}>
      <span className="status-dot" />
      <span className="status-label">
        {status === 'connected' && (message || 'Ready')}
        {status === 'disconnected' && 'Backend offline'}
        {status === 'processing' && (message || 'Processing...')}
      </span>
    </div>
  )
}

