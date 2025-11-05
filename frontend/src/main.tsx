import React from 'react'
import { createRoot } from 'react-dom/client'
import { BrowserRouter, Routes, Route, Link } from 'react-router-dom'
import UploadPage from './pages/UploadPage'
import RunDetail from './pages/RunDetail'

function App(){
  return (
    <BrowserRouter>
      <nav style={{padding:10}}>
        <Link to="/">Upload</Link>
      </nav>
      <Routes>
        <Route path="/" element={<UploadPage/>} />
        <Route path="/runs/:id" element={<RunDetail/>} />
      </Routes>
    </BrowserRouter>
  )
}

createRoot(document.getElementById('root')!).render(<App />)
