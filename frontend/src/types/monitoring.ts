// 业务指标类型
export interface BusinessMetrics {
  transaction_count: number
  risk_intercept_count: number
  false_positive_count: number
  false_negative_count: number
  intercept_rate: number
  false_positive_rate: number
  false_negative_rate: number
  start_time: string
}

// 系统指标类型
export interface SystemMetrics {
  request_count: number
  total_response_time: number
  error_count: number
  avg_response_time: number
  p99_response_time: number
  error_rate: number
  throughput: number
  start_time: string
}

// 告警类型
export interface Alert {
  level: 'warning' | 'critical' | 'info'
  metric: string
  value: number
  threshold: number
  message: string
}

