import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import './index.css'
import App from './App.tsx'

// 全局错误处理
window.addEventListener('error', (event) => {
  console.error('全局错误:', event.error)
})

window.addEventListener('unhandledrejection', (event) => {
  console.error('未处理的 Promise 拒绝:', event.reason)
})

// 处理 URL 中的 # 符号，重定向到正确路径
if (window.location.hash && window.location.hash !== '#') {
  const hash = window.location.hash.slice(1)
  if (hash.startsWith('/')) {
    window.history.replaceState(null, '', hash)
  } else {
    window.history.replaceState(null, '', '/')
  }
} else if (window.location.hash === '#') {
  window.history.replaceState(null, '', '/')
}

createRoot(document.getElementById('root')!).render(
  <StrictMode>
    <App />
  </StrictMode>,
)
