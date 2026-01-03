import React, { useState } from 'react'
import { Card, Form, Input, InputNumber, Button, Space, Tag, message, Descriptions } from 'antd'
import { evaluateRule } from '@/services/rule'
import Loading from '@/components/Common/Loading'
import type { RuleEvaluateRequest, RuleEvaluateResult } from '@/types/rule'

const RuleEngine: React.FC = () => {
  const [form] = Form.useForm()
  const [loading, setLoading] = useState(false)
  const [result, setResult] = useState<RuleEvaluateResult | null>(null)

  const handleEvaluate = async (values: RuleEvaluateRequest) => {
    try {
      setLoading(true)
      const response = await evaluateRule({
        customer_id: values.customer_id,
        transaction_amount: values.transaction_amount,
        transaction_type: values.transaction_type,
        context: values.context,
      })
      setResult(response)
      message.success('规则评估完成')
    } catch (error) {
      message.error('规则评估失败')
      console.error(error)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div>
      <h1 style={{ marginBottom: '24px', fontSize: '20px', fontWeight: 600 }}>规则引擎</h1>

      <Card
        title="规则评估测试"
        style={{ marginBottom: '24px', border: '1px solid #e8e8e8', borderRadius: 0 }}
      >
        <Form
          form={form}
          layout="vertical"
          onFinish={handleEvaluate}
        >
          <Form.Item
            name="customer_id"
            label="客户ID"
            rules={[{ required: true, message: '请输入客户ID' }]}
          >
            <Input placeholder="例如: customer_001" />
          </Form.Item>

          <Form.Item
            name="transaction_amount"
            label="交易金额"
          >
            <InputNumber
              style={{ width: '100%' }}
              placeholder="例如: 10000"
              min={0}
            />
          </Form.Item>

          <Form.Item
            name="transaction_type"
            label="交易类型"
          >
            <Input placeholder="例如: transfer, payment, withdrawal" />
          </Form.Item>

          <Form.Item>
            <Button type="primary" htmlType="submit" loading={loading}>
              执行规则评估
            </Button>
          </Form.Item>
        </Form>
      </Card>

      {loading && <Loading tip="评估中..." />}

      {result && !loading && (
        <Card
          title="评估结果"
          style={{ border: '1px solid #e8e8e8', borderRadius: 0 }}
        >
          <Descriptions column={1} bordered>
            <Descriptions.Item label="评估状态">
              <Tag color={result.passed ? 'success' : 'error'}>
                {result.passed ? '通过' : '拦截'}
              </Tag>
            </Descriptions.Item>
            {result.matched_rules && result.matched_rules.length > 0 && (
              <Descriptions.Item label="匹配规则">
                <Space direction="vertical">
                  {result.matched_rules.map((rule, index) => (
                    <div key={index}>
                      <Tag color="blue">{rule.rule_id}</Tag>
                      {rule.rule_name && <span>{rule.rule_name}</span>}
                      {rule.action && <Tag>{rule.action}</Tag>}
                    </div>
                  ))}
                </Space>
              </Descriptions.Item>
            )}
            <Descriptions.Item label="详细信息">
              <pre style={{ background: '#f5f5f5', padding: '12px', borderRadius: '0' }}>
                {JSON.stringify(result, null, 2)}
              </pre>
            </Descriptions.Item>
          </Descriptions>
        </Card>
      )}
    </div>
  )
}

export default RuleEngine

