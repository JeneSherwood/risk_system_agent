// API 响应基础类型
export interface ApiResponse<T = any> {
  data?: T
  error?: string
  message?: string
}

// 系统信息类型
export interface SystemInfo {
  name: string
  version: string
  status: string
  phase: string
  demo_mode: boolean
}

// 健康检查类型
export interface HealthStatus {
  status: string
  demo_mode: boolean
}

