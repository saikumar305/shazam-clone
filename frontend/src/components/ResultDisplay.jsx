import './ResultDisplay.css'

function ResultDisplay({ result }) {
  if (!result) return null

  const getResultType = () => {
    if (result.status === 'MATCHED') return 'success'
    if (result.status === 'NO_MATCH') return 'no-match'
    return 'error'
  }

  const getResultTitle = () => {
    if (result.status === 'MATCHED') return '✅ Song Identified!'
    if (result.status === 'NO_MATCH') return '🔍 No Match Found'
    return '❌ Error'
  }

  const getResultContent = () => {
    if (result.status === 'MATCHED') {
      return (
        <>
          <div className="song-info">
            <div className="song-title">{result.title}</div>
            {result.artist && <div className="song-artist">by {result.artist}</div>}
          </div>
          <div className="confidence-bar">
            <div className="confidence-label">
              <strong>Confidence:</strong> {(result.confidence * 100).toFixed(1)}%
            </div>
            <div className="progress-bar">
              <div 
                className="progress-fill" 
                style={{ width: `${(result.confidence * 100).toFixed(1)}%` }}
              ></div>
            </div>
          </div>
        </>
      )
    }
    if (result.status === 'NO_MATCH') {
      return (
        <p>
          The song could not be identified. Try recording a clearer sample or ensure the song is in
          the database.
        </p>
      )
    }
    return (
      <p>
        Failed to identify song: {result.error || 'Unknown error'}. Make sure the backend server is
        running.
      </p>
    )
  }

  return (
    <div className={`result ${getResultType()}`}>
      <div className="result-title">{getResultTitle()}</div>
      <div className="result-details">{getResultContent()}</div>
    </div>
  )
}

export default ResultDisplay
