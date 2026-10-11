import { useEffect, useRef } from 'react'

interface WaveformProps {
  active: boolean
  bars?: number
}

export default function Waveform({ active, bars = 32 }: WaveformProps) {
  const containerRef = useRef<HTMLDivElement>(null)

  useEffect(() => {
    const container = containerRef.current
    if (!container) return
    container.innerHTML = ''
    for (let i = 0; i < bars; i++) {
      const bar = document.createElement('div')
      bar.className = 'waveform-bar'
      bar.style.animationDelay = `${i * 0.03}s`
      if (active) bar.classList.add('active')
      container.appendChild(bar)
    }
  }, [active, bars])

  return <div className={`waveform ${active ? 'active' : ''}`} ref={containerRef} />
}

