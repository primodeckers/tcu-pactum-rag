import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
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

createRoot(document.getElementById('root')!).render(
  <StrictMode>
    <App />
  </StrictMode>,
)
