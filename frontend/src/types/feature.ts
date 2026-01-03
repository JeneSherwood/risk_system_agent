// 特征请求类型
export interface FeatureRequest {
  entity_id: string
  feature_names: string[]
  use_cache?: boolean
}

// 特征响应类型
export interface FeatureResponse {
  entity_id: string
  features: Record<string, any>
  cached: boolean
}

