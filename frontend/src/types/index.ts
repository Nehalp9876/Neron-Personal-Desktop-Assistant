export interface Message {
  id: string
  role: 'user' | 'assistant' | 'system'
  content: string
  timestamp: number
}

export interface PlanStep {
  id: string
  action: string
  tool: string
  params: Record<string, unknown>
}

export interface TaskPlan {
  steps: PlanStep[]
  reasoning: string
}

export interface TaskResult {
  plan: TaskPlan
  results: Array<{
    success: boolean
    message: string
    data?: Record<string, unknown>
    error?: string | null
  }>
}

export interface ToolInfo {
  name: string
  description: string
}

export interface SessionInfo {
  id: string
  createdAt: number
}

export type ConnectionStatus = 'connected' | 'disconnected' | 'connecting'

export interface WebSocketMessage {
  type: string
  [key: string]: unknown
}

