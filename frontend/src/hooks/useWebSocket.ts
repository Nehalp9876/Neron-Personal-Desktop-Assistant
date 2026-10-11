import { useCallback, useEffect, useRef, useState } from 'react'
import type { ConnectionStatus, WebSocketMessage } from '../types'

const WS_URL = 'ws://localhost:8000/ws'

export function useWebSocket() {
  const [status, setStatus] = useState<ConnectionStatus>('disconnected')
  const [messages, setMessages] = useState<WebSocketMessage[]>([])
  const wsRef = useRef<WebSocket | null>(null)

  const connect = useCallback(() => {
    try {
      const ws = new WebSocket(WS_URL)
      wsRef.current = ws

      ws.onopen = () => setStatus('connected')
      ws.onclose = () => {
        setStatus('disconnected')
        // Auto-reconnect after 3 seconds
        setTimeout(connect, 3000)
      }
      ws.onerror = () => {
        setStatus('disconnected')
        ws.close()
      }
      ws.onmessage = (event) => {
        try {
          const data = JSON.parse(event.data) as WebSocketMessage
          setMessages((prev) => [...prev, data])
        } catch {
          /* ignore malformed messages */
        }
      }
    } catch {
      setStatus('disconnected')
    }
  }, [])

  const send = useCallback((data: Record<string, unknown>) => {
    if (wsRef.current?.readyState === WebSocket.OPEN) {
      wsRef.current.send(JSON.stringify(data))
    }
  }, [])

  const disconnect = useCallback(() => {
    wsRef.current?.close()
  }, [])

  useEffect(() => {
    connect()
    return () => wsRef.current?.close()
  }, [connect])

  return { status, messages, send, connect, disconnect }
}

