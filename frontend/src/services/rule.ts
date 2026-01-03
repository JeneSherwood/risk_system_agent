import request from '@/utils/request'
import type { RuleEvaluateRequest, RuleEvaluateResult } from '@/types/rule'

// 规则引擎 API
export const evaluateRule = (params: RuleEvaluateRequest): Promise<RuleEvaluateResult> => {
  return request.post('/api/rules/evaluate', params)
}

