import { useState, useEffect } from 'react'
import AudioUpload from './components/AudioUpload'
import AudioRecorder from './components/AudioRecorder'
import ResultDisplay from './components/ResultDisplay'
import './App.css'

const API_URL = 'http://localhost:8000'

function App() {
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)
  const [stats, setStats] = useState(null)

  useEffect(() => {
    fetchStats()
  }, [])

  const fetchStats = async () => {
    try {
      const response = await fetch(`${API_URL}/stats`)
      const data = await response.json()
      setStats(data)
    } catch (error) {
      console.error('Failed to fetch stats:', error)
    }
  }

  const handleAudioFile = async (file) => {
    setResult(null)
    setLoading(true)

    const formData = new FormData()
    formData.append('file', file)

    try {
      const response = await fetch(`${API_URL}/identify`, {
        method: 'POST',
        body: formData,
      })

      const data = await response.json()
      setResult(data)
    } catch (error) {
      setResult({
        status: 'ERROR',
        error: error.message,
      })
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="app">
      <div className="container">
        <header>
          <h1>🎵 Shazam Clone</h1>
          <p className="subtitle">Identify songs instantly</p>
          {stats && (
            <div className="stats">
              <span className="stats-badge">
                📚 {stats.total_songs} {stats.total_songs === 1 ? 'song' : 'songs'} in database
              </span>
            </div>
          )}
        </header>

        <AudioUpload onFileSelected={handleAudioFile} disabled={loading} />

        <div className="divider">OR</div>

        <AudioRecorder onRecordingComplete={handleAudioFile} disabled={loading} />

        {loading && (
          <div className="loading">
            <div className="spinner"></div>
            <p>Identifying song...</p>
          </div>
        )}

        {result && <ResultDisplay result={result} />}
      </div>
    </div>
  )
}

export default App
