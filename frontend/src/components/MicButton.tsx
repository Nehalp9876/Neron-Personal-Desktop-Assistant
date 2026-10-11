import { useRef, useState } from 'react'

interface MicButtonProps {
  onTranscript: (text: string) => void
  disabled?: boolean
}

export default function MicButton({ onTranscript, disabled }: MicButtonProps) {
  const [listening, setListening] = useState(false)
  const recognitionRef = useRef<{
    start: () => void
    stop: () => void
    onresult: ((event: { results: ArrayLike<ArrayLike<{ transcript: string }>> }) => void) | null
    onend: (() => void) | null
    onerror: (() => void) | null
  } | null>(null)

  const getRecognition = () => {
    if (recognitionRef.current) return recognitionRef.current
    const w = window as unknown as Record<string, unknown>
    const SpeechRecognition = w.SpeechRecognition || w.webkitSpeechRecognition
    if (!SpeechRecognition) return null
    const recognition = new (SpeechRecognition as new () => {
      start: () => void
      stop: () => void
      onresult: ((event: { results: ArrayLike<ArrayLike<{ transcript: string }>> }) => void) | null
      onend: (() => void) | null
      onerror: (() => void) | null
    })()
    recognition.onresult = (event) => {
      const transcript = Array.from(event.results)
        .map((r) => Array.from(r).map((alt) => alt.transcript).join(''))
        .join('')
      if (transcript) onTranscript(transcript)
    }
    recognition.onend = () => setListening(false)
    recognition.onerror = () => setListening(false)
    recognitionRef.current = recognition
    return recognition
  }

  const toggleListening = () => {
    const recognition = getRecognition()
    if (!recognition) return
    if (listening) {
      recognition.stop()
      setListening(false)
    } else {
      recognition.start()
      setListening(true)
    }
  }

  return (
    <button
      className={`mic-button ${listening ? 'listening' : ''}`}
      onClick={toggleListening}
      disabled={disabled}
      title={listening ? 'Stop listening' : 'Start listening'}
    >
      {listening ? '🔴' : '🎤'}
    </button>
  )
}

