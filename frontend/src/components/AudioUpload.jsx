import { useState, useRef } from 'react'
import './AudioUpload.css'

function AudioUpload({ onFileSelected, disabled }) {
  const [fileName, setFileName] = useState('')
  const [isDragging, setIsDragging] = useState(false)
  const fileInputRef = useRef(null)

  const handleFileChange = (e) => {
    const file = e.target.files[0]
    if (file) {
      setFileName(file.name)
      onFileSelected(file)
    }
  }

  const handleDragOver = (e) => {
    e.preventDefault()
    setIsDragging(true)
  }

  const handleDragLeave = () => {
    setIsDragging(false)
  }

  const handleDrop = (e) => {
    e.preventDefault()
    setIsDragging(false)

    const file = e.dataTransfer.files[0]
    if (file && file.type.startsWith('audio/')) {
      setFileName(file.name)
      onFileSelected(file)
    }
  }

  const handleClick = () => {
    if (!disabled) {
      fileInputRef.current.click()
    }
  }

  return (
    <div className="section">
      <h2 className="section-title">Upload Audio File</h2>
      <div
        className={`upload-area ${isDragging ? 'dragover' : ''} ${disabled ? 'disabled' : ''}`}
        onClick={handleClick}
        onDragOver={handleDragOver}
        onDragLeave={handleDragLeave}
        onDrop={handleDrop}
      >
        <div className="upload-icon">📁</div>
        <div>Click to upload or drag and drop</div>
        <div className="upload-hint">Supports MP3, WAV, M4A, FLAC</div>
        <input
          ref={fileInputRef}
          type="file"
          accept="audio/*"
          onChange={handleFileChange}
          style={{ display: 'none' }}
        />
        {fileName && <div className="file-name">{fileName}</div>}
      </div>
    </div>
  )
}

export default AudioUpload
