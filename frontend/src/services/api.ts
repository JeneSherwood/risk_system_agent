import request from '@/utils/request'
import type { SystemInfo, HealthStatus } from '@/types/api'

// 系统 API
export const getSystemInfo = (): Promise<SystemInfo> => {
  return request.get('/')
}

export const getHealthStatus = (): Promise<HealthStatus> => {
  return request.get('/health')
}

