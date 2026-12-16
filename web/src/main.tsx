import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import { BrowserRouter, Navigate, Route, Routes } from 'react-router-dom'
import '@fontsource/martian-mono/400.css'
import '@fontsource/mohave/700.css'
import '@fontsource/prociono/400.css'
import '@fontsource/sofia-sans/400.css'
import '@fontsource/sofia-sans/500.css'
import '@fontsource/sofia-sans/600.css'
import '@fontsource/sofia-sans/700.css'
import '@fontsource/sofia-sans-condensed/500.css'
import '@fontsource/sofia-sans-condensed/600.css'
import '@fontsource/sofia-sans-condensed/700.css'
import '@fontsource/song-myung/400.css'
import './index.css'
import App from './App.tsx'
import Dashboard from './dashboard/Dashboard.tsx'

createRoot(document.getElementById('root')!).render(
  <StrictMode>
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<App />} />
        <Route path="/dashboard" element={<Dashboard />} />
        <Route path="*" element={<Navigate to="/" replace />} />
      </Routes>
    </BrowserRouter>
  </StrictMode>,
)
