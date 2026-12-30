import '@testing-library/jest-dom/vitest'
import { QueryClient, QueryClientProvider } from '@tanstack/react-query'
import { render, screen } from '@testing-library/react'
import { BrowserRouter } from 'react-router-dom'
import { describe, expect, it, vi } from 'vitest'
import axios from 'axios'

import App from './App'

vi.mock('axios')

describe('App', () => {
  it('renders the foundation heading', () => {
    vi.mocked(axios.get).mockResolvedValue({
      data: {
        name: 'Enterprise AI Assistant',
        version: '0.1.0',
        environment: 'test',
      },
    })

    const queryClient = new QueryClient({
      defaultOptions: { queries: { retry: false } },
    })

    render(
      <QueryClientProvider client={queryClient}>
        <BrowserRouter>
          <App />
        </BrowserRouter>
      </QueryClientProvider>,
    )

    expect(screen.getByRole('heading', { name: 'Enterprise AI Assistant' })).toBeInTheDocument()
  })
})
