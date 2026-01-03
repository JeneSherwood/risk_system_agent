import request from '@/utils/request'
import type { FeatureRequest, FeatureResponse } from '@/types/feature'

// 特征服务 API
export const getFeatures = (params: FeatureRequest): Promise<FeatureResponse> => {
  return request.post('/api/features', params)
}

