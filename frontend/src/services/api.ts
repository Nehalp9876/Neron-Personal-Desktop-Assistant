import axios from 'axios'
import type { TaskResult, ToolInfo } from '../types'

const api = axios.create({
  baseURL: 'http://localhost:8000',
  timeout: 180000,
})

export async function getHealth(): Promise<boolean> {
  try {
    const res = await api.get('/health')
    return res.data?.status === 'ok'
  } catch {
    return false
  }
}

export async function processTask(task: string, sessionId?: string): Promise<TaskResult> {
  const res = await api.post('/task', { task, session_id: sessionId })
  return res.data
}

export async function getTools(): Promise<ToolInfo[]> {
  const res = await api.get('/tools')
  return res.data.tools
}

export async function getSessionHistory(sessionId: string): Promise<unknown> {
  const res = await api.get(`/sessions/${sessionId}/history`)
  return res.data
}

