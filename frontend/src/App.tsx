import { useQuery } from '@tanstack/react-query'
import axios from 'axios'
import { CircleCheck, CircleX, Server } from 'lucide-react'
import './App.css'

type ApplicationStatus = {
  name: string
  version: string
  environment: string
}

async function fetchStatus(): Promise<ApplicationStatus> {
  const response = await axios.get<ApplicationStatus>('/api/v1/status')
  return response.data
}

function App() {
  const status = useQuery({
    queryKey: ['application-status'],
    queryFn: fetchStatus,
  })

  return (
    <main className="app-shell">
      <section className="foundation-card" aria-live="polite">
        <div className="icon-badge">
          <Server aria-hidden="true" />
        </div>
        <p className="eyebrow">Winfo AI Assist</p>
        <h1>Enterprise AI Assistant</h1>
        <p className="subtitle">
          Project foundation is ready for milestone-based implementation.
        </p>

        {status.isLoading && <p className="status-line">Connecting to the API…</p>}
        {status.isError && (
          <p className="status-line status-error">
            <CircleX aria-hidden="true" />
            Backend unavailable
          </p>
        )}
        {status.data && (
          <div className="status-grid">
            <span>
              <CircleCheck aria-hidden="true" />
              API connected
            </span>
            <span>{status.data.environment}</span>
            <span>v{status.data.version}</span>
          </div>
        )}
      </section>
    </main>
  )
}

export default App
