# Shazam Clone Frontend

A modern React frontend for the Shazam Clone API built with Vite.

## Features

- 📁 **Audio Upload**: Drag-and-drop or click to upload audio files
- 🎤 **Audio Recording**: Record audio directly from your microphone
- 🎵 **Song Identification**: Displays matched songs with confidence scores
- ⚛️ **React Components**: Clean, modular component architecture
- 🎨 **Modern UI**: Gradient design with smooth animations

## Project Structure

```
frontend/
├── src/
│   ├── components/
│   │   ├── AudioUpload.jsx       # File upload component
│   │   ├── AudioUpload.css
│   │   ├── AudioRecorder.jsx     # Audio recording component
│   │   ├── AudioRecorder.css
│   │   ├── ResultDisplay.jsx     # Results display component
│   │   └── ResultDisplay.css
│   ├── App.jsx                   # Main app component
│   ├── App.css
│   ├── main.jsx                  # React entry point
│   └── index.css                 # Global styles
├── index.html                    # HTML template
├── package.json                  # Dependencies
└── vite.config.js               # Vite configuration
```

## Getting Started

### Prerequisites

- Node.js 18+ and npm/yarn/pnpm
- Backend server running on `http://localhost:8000`

### Installation

```bash
cd frontend
npm install
```

### Development

```bash
npm run dev
```

Visit `http://localhost:3000` in your browser.

### Build for Production

```bash
npm run build
npm run preview
```

## Components

### AudioUpload
Handles file uploads with drag-and-drop support. Accepts audio files in various formats (MP3, WAV, M4A, FLAC).

### AudioRecorder
Records audio from the user's microphone using the MediaRecorder API. Shows a real-time timer during recording.

### ResultDisplay
Displays identification results with different states:
- ✅ Success: Shows song ID and confidence percentage
- 🔍 No Match: Song not found in database
- ❌ Error: Connection or processing errors

## Configuration

Edit the `API_URL` constant in [src/App.jsx](src/App.jsx) to point to your backend:

```javascript
const API_URL = 'http://localhost:8000'
```

## Browser Compatibility

- Chrome/Edge: ✅ Full support
- Firefox: ✅ Full support
- Safari: ✅ Full support
- Microphone recording requires HTTPS in production

## Technologies

- React 18
- Vite 5
- Native Web APIs (MediaRecorder, Fetch, FormData)
