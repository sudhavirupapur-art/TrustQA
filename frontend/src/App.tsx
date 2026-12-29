
import { useEffect, useState } from 'react'
import axios from 'axios'

function App() {
  const [apiStatus, setApiStatus] = useState('Checking...')
  const [error, setError] = useState('')

  useEffect(() => {
    axios
      .get('http://127.0.0.1:8000/api/v1/health')
      .then((response) => {
        setApiStatus(response.data.status)
      })
      .catch(() => {
        setApiStatus('Unavailable')
        setError('Could not connect to TrustQA API')
      })
  }, [])

  return (
    <main className="min-h-screen bg-slate-950 text-white flex flex-col items-center justify-center gap-4">
      <h1 className="text-5xl font-bold text-cyan-400">
        TrustQA
      </h1>

      <p className="text-slate-400">
        Intelligent Software Quality Assurance
      </p>

      <div className="rounded-xl border border-slate-700 p-5 mt-4">
        <p className="text-lg">
          Backend Status: <span className="text-cyan-400">{apiStatus}</span>
        </p>
        {error && <p className="text-red-400 mt-2">{error}</p>}
      </div>
    </main>
  )
}

export default App
