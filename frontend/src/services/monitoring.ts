import request from '@/utils/request'
import type { BusinessMetrics, SystemMetrics } from '@/types/monitoring'

// 监控服务 API
export const getBusinessMetrics = (): Promise<BusinessMetrics> => {
  return request.get('/api/monitoring/business')
}

export const getSystemMetrics = (): Promise<SystemMetrics> => {
  return request.get('/api/monitoring/system')
}

