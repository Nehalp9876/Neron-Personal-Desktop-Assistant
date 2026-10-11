import { useEffect, useRef } from 'react'
import Message from './Message'
import type { Message as MessageType } from '../types'

interface ChatWindowProps {
  messages: MessageType[]
  loading?: boolean
}

export default function ChatWindow({ messages, loading }: ChatWindowProps) {
  const endRef = useRef<HTMLDivElement>(null)

  useEffect(() => {
    endRef.current?.scrollIntoView({ behavior: 'smooth' })
  }, [messages, loading])

  return (
    <div className="chat-window">
      {messages.length === 0 && (
        <div className="chat-empty">
          <div className="chat-empty-icon">🤖</div>
          <h2>Start a conversation with Neron</h2>
          <p>Ask me to open apps, search the web, manage files, and more.</p>
        </div>
      )}

      {messages.map((msg) => (
        <Message key={msg.id} message={msg} />
      ))}

      {loading && (
        <div className="message message-assistant">
          <div className="message-avatar">🤖</div>
          <div className="message-bubble typing-indicator">
            <span />
            <span />
            <span />
          </div>
        </div>
      )}

      <div ref={endRef} />
    </div>
  )
}

