import React, { useEffect, useRef, useState } from 'react'
import maplibregl from 'maplibre-gl'

const apiBase = import.meta.env.VITE_API_BASE || 'http://localhost:8000/api/v1'

export default function App() {
  const mapRef = useRef<HTMLDivElement>(null)
  const [status, setStatus] = useState<string>('loading')

  useEffect(() => {
    fetch(`${apiBase}/health`).then(r => r.json()).then(d => setStatus(d.status)).catch(() => setStatus('error'))
  }, [])

  useEffect(() => {
    if (!mapRef.current) return
    const map = new maplibregl.Map({
      container: mapRef.current,
      style: 'https://basemaps.cartocdn.com/gl/positron-gl-style/style.json',
      center: [0, 20],
      zoom: 2,
    })
    return () => map.remove()
  }, [])

  return (
    <div style={{ display: 'grid', gridTemplateColumns: '2fr 1fr', height: '100vh' }}>
      <div ref={mapRef} />
      <div style={{ padding: 12, overflow: 'auto', borderLeft: '1px solid #e5e7eb' }}>
        <h2>Insights</h2>
        <div>Backend: {status}</div>
        <section>
          <h3>Time Rail (stub)</h3>
          <div style={{ display: 'flex', gap: 8 }}>
            {['T+24','T+48','T+72','T+96'].map(w => <button key={w}>{w}</button>)}
          </div>
        </section>
      </div>
    </div>
  )
}

