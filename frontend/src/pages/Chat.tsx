import { useState } from 'react'
import ChatWindow from '../components/ChatWindow'
import MicButton from '../components/MicButton'
import Header from '../components/Header'
import { processTask } from '../services/api'
import type { Message } from '../types'

export default function Chat() {
  const [messages, setMessages] = useState<Message[]>([])
  const [input, setInput] = useState('')
  const [loading, setLoading] = useState(false)
  const [voiceReply, setVoiceReply] = useState(true)
  const [sessionId] = useState(() => `session-${Date.now()}`)

  const speakText = (text: string) => {
    if (!voiceReply || typeof window === 'undefined' || !('speechSynthesis' in window)) return
    window.speechSynthesis.cancel()
    const utterance = new SpeechSynthesisUtterance(text)
    window.speechSynthesis.speak(utterance)
  }

  const addMessage = (role: Message['role'], content: string) => {
    const msg: Message = { id: crypto.randomUUID(), role, content, timestamp: Date.now() }
    setMessages((prev) => [...prev, msg])
  }

  const handleSend = async () => {
    const text = input.trim()
    if (!text || loading) return

    setInput('')
    addMessage('user', text)
    setLoading(true)

    try {
      const result = await processTask(text, sessionId)
      const summary =
        result.results
          .map((r) => (r.success ? r.message : `⚠️ ${r.error || r.message}`))
          .filter(Boolean)
          .join('\n') || 'Task completed.'
      const reasoning = result.plan?.reasoning
      const response = reasoning ? `*${reasoning}*\n\n${summary}` : summary
      addMessage('assistant', response)
      speakText(summary)
    } catch (error) {
      addMessage(
        'assistant',
        `❌ Failed to process task: ${error instanceof Error ? error.message : 'Unknown error'}`,
      )
    } finally {
      setLoading(false)
    }
  }

  const handleTranscript = (transcript: string) => {
    setInput((prev) => (prev ? `${prev} ${transcript}` : transcript))
  }

  return (
    <div className="page chat-page">
      <Header title="Chat" subtitle="Talk to Neron" />
      <ChatWindow messages={messages} loading={loading} />

      <div className="chat-input-bar">
        <MicButton onTranscript={handleTranscript} disabled={loading} />
        <button
          className="mic-button"
          onClick={() => {
            if (voiceReply && 'speechSynthesis' in window) window.speechSynthesis.cancel()
            setVoiceReply((v) => !v)
          }}
          title={voiceReply ? 'Mute voice reply' : 'Enable voice reply'}
        >
          {voiceReply ? '🔊' : '🔇'}
        </button>
        <input
          className="chat-input"
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={(e) => {
            if (e.key === 'Enter' && !e.shiftKey) {
              e.preventDefault()
              handleSend()
            }
          }}
          placeholder="Type a task or command..."
        />
        <button className="btn btn-primary send-btn" onClick={handleSend} disabled={loading || !input.trim()}>
          Send
        </button>
      </div>
    </div>
  )
}

