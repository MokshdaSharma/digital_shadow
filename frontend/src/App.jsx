import { useState, useEffect } from 'react'
import './App.css'

const API_BASE = 'http://localhost:8000/dashboard'
const API_KEY = 'default-dev-key' // As configured in the backend

function App() {
  const [metrics, setMetrics] = useState(null)
  const [timeline, setTimeline] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(() => {
    const fetchData = async () => {
      try {
        const headers = { 'X-API-Key': API_KEY }
        
        // Fetch Metrics
        const metricsRes = await fetch(`${API_BASE}/metrics`, { headers })
        if (!metricsRes.ok) throw new Error('Failed to fetch metrics')
        const metricsData = await metricsRes.json()
        
        // Fetch Timeline
        const timelineRes = await fetch(`${API_BASE}/timeline`, { headers })
        if (!timelineRes.ok) throw new Error('Failed to fetch timeline')
        const timelineData = await timelineRes.json()
        
        setMetrics(metricsData)
        setTimeline(timelineData)
        setLoading(false)
      } catch (err) {
        setError(err.message)
        setLoading(false)
      }
    }

    fetchData()
    const interval = setInterval(fetchData, 5000)
    return () => clearInterval(interval)
  }, [])

  if (loading) {
    return (
      <div style={{ display: 'flex', height: '100vh', alignItems: 'center', justifyContent: 'center' }}>
        <h2>Initializing Digital Twin Interface...</h2>
      </div>
    )
  }

  if (error) {
    return (
      <div style={{ padding: '24px', color: '#ff4b4b' }}>
        <h2>Connection Error</h2>
        <p>{error}</p>
        <p>Ensure the FastAPI server is running on port 8000.</p>
      </div>
    )
  }

  const traits = [
    { name: 'Openness', value: 85, desc: 'Willingness to try new things and think creatively.' },
    { name: 'Conscientiousness', value: 92, desc: 'Tendency to be organized and dependable.' },
    { name: 'Extraversion', value: 45, desc: 'Outgoing nature and energy derived from interaction.' },
    { name: 'Agreeableness', value: 70, desc: 'Compassion and cooperativeness towards others.' },
    { name: 'Neuroticism', value: 20, desc: 'Sensitivity to negative emotions like stress.' },
  ]

  return (
    <div className="dashboard-layout">
      
      {/* Header */}
      <header className="header">
        <div>
          <h1 className="header-title">Digital Shadow Engine</h1>
          <p style={{ color: 'var(--text-secondary)', marginTop: '8px', maxWidth: '600px', lineHeight: '1.5' }}>
            This dashboard monitors your AI Digital Twin. It visualizes the AI's internal state, the memories it has ingested, and the autonomous agents currently active in the swarm.
          </p>
        </div>
        <div className="system-status">
          <span className="status-indicator"></span>
          System Online
        </div>
      </header>

      {/* Left Column: Personality & Metrics */}
      <aside>
        <div className="glass-panel" style={{ marginBottom: '24px' }}>
          <h2>Swarm & Memory State</h2>
          <p className="explainer-text">Real-time metrics from the vector database and agent coordinator.</p>
          <div className="metrics-grid" style={{ marginTop: '16px' }}>
            <div className="metric-card">
              <div className="value-highlight">{metrics.active_agents}</div>
              <div className="sub-text">Active Agents</div>
              <p className="explainer-text" style={{ fontSize: '11px', marginTop: '4px' }}>AI workers currently running tasks.</p>
            </div>
            <div className="metric-card">
              <div className="value-highlight">{metrics.memories_indexed}</div>
              <div className="sub-text">Memories Indexed</div>
              <p className="explainer-text" style={{ fontSize: '11px', marginTop: '4px' }}>Total facts stored in the Qdrant Vector DB.</p>
            </div>
            <div className="metric-card">
              <div className="value-highlight" style={{ fontSize: '1.5rem', marginTop: '16px' }}>
                {metrics.current_emotion}
              </div>
              <div className="sub-text">Emotional State</div>
              <p className="explainer-text" style={{ fontSize: '11px', marginTop: '4px' }}>The AI's current simulated mood.</p>
            </div>
          </div>
        </div>

        <div className="glass-panel">
          <h2>Personality Profile</h2>
          <p className="explainer-text" style={{ marginBottom: '16px' }}>The Big Five personality traits defining your digital clone's behavior model.</p>
          <div className="radar-container">
            {traits.map(trait => (
              <div key={trait.name} className="trait-bar-wrapper">
                <div className="trait-label" title={trait.desc}>
                  <span>{trait.name} ⓘ</span>
                  <span>{trait.value}%</span>
                </div>
                <div className="trait-bar-bg">
                  <div className="trait-bar-fill" style={{ width: `${trait.value}%` }}></div>
                </div>
              </div>
            ))}
          </div>
        </div>
      </aside>

      {/* Right Column: Timeline */}
      <main>
        <div className="glass-panel" style={{ height: '100%' }}>
          <h2>Episodic Memory Timeline</h2>
          <p className="explainer-text" style={{ marginBottom: '16px' }}>A chronological feed of events, documents, and code commits the Digital Shadow has ingested and remembered.</p>
          <div className="timeline-container">
            {timeline.length === 0 ? (
              <p className="sub-text">No recent memories.</p>
            ) : (
              timeline.map((item, idx) => (
                <div key={idx} className="timeline-item">
                  <div className="timeline-time">
                    {new Date(item.timestamp).toLocaleString()}
                  </div>
                  <div className="timeline-content">
                    {item.event}
                  </div>
                </div>
              ))
            )}
          </div>
        </div>
      </main>

    </div>
  )
}

export default App
