// 规则评估请求类型
export interface RuleEvaluateRequest {
  customer_id: string
  transaction_amount?: number
  transaction_type?: string
  context?: Record<string, any>
}

// 规则评估结果类型
export interface RuleEvaluateResult {
  matched_rules?: Array<{
    rule_id: string
    rule_name?: string
    action?: string
    priority?: number
  }>
  passed: boolean
  [key: string]: any
}

