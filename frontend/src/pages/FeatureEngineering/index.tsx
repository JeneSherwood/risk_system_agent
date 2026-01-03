import React, { useState } from 'react'
import { Card, Form, Input, Button, Table, Space, Tag, message, Switch } from 'antd'
import { getFeatures } from '@/services/feature'
import Loading from '@/components/Common/Loading'
import type { FeatureRequest, FeatureResponse } from '@/types/feature'

const FeatureEngineering: React.FC = () => {
  const [form] = Form.useForm()
  const [loading, setLoading] = useState(false)
  const [result, setResult] = useState<FeatureResponse | null>(null)

  const handleQuery = async (values: any) => {
    try {
      setLoading(true)
      const featureNames = Array.isArray(values.feature_names)
        ? values.feature_names
        : typeof values.feature_names === 'string'
          ? values.feature_names.split(',').map((s: string) => s.trim())
          : []

      const response = await getFeatures({
        entity_id: values.entity_id,
        feature_names: featureNames,
        use_cache: values.use_cache ?? true,
      })
      setResult(response)
      message.success('查询成功')
    } catch (error) {
      message.error('查询失败')
      console.error(error)
    } finally {
      setLoading(false)
    }
  }

  const columns = [
    {
      title: '特征名称',
      dataIndex: 'name',
      key: 'name',
    },
    {
      title: '特征值',
      dataIndex: 'value',
      key: 'value',
      render: (value: any) => {
        if (typeof value === 'object') {
          return JSON.stringify(value)
        }
        return String(value)
      },
    },
  ]

  const tableData = result
    ? Object.entries(result.features).map(([name, value]) => ({
      key: name,
      name,
      value,
    }))
    : []

  return (
    <div>
      <h1 style={{ marginBottom: '24px', fontSize: '20px', fontWeight: 600 }}>特征工程</h1>

      <Card
        title="特征查询"
        style={{ marginBottom: '24px', border: '1px solid #e8e8e8', borderRadius: 0 }}
      >
        <Form
          form={form}
          layout="vertical"
          onFinish={handleQuery}
          initialValues={{
            use_cache: true,
          }}
        >
          <Form.Item
            name="entity_id"
            label="实体ID"
            rules={[{ required: true, message: '请输入实体ID' }]}
          >
            <Input placeholder="例如: customer_001" />
          </Form.Item>

          <Form.Item
            name="feature_names"
            label="特征名称（逗号分隔）"
            rules={[{ required: true, message: '请输入特征名称' }]}
          >
            <Input placeholder="例如: age, income, transaction_count" />
          </Form.Item>

          <Form.Item name="use_cache" valuePropName="checked">
            <Space>
              <Switch />
              <span>使用缓存</span>
            </Space>
          </Form.Item>

          <Form.Item>
            <Button type="primary" htmlType="submit" loading={loading}>
              查询特征
            </Button>
          </Form.Item>
        </Form>
      </Card>

      {loading && <Loading tip="查询中..." />}

      {result && !loading && (
        <Card
          title="查询结果"
          style={{ border: '1px solid #e8e8e8', borderRadius: 0 }}
        >
          <Space style={{ marginBottom: '16px' }}>
            <span>实体ID: {result.entity_id}</span>
            <Tag color={result.cached ? 'blue' : 'default'}>
              {result.cached ? '缓存' : '实时'}
            </Tag>
          </Space>
          <Table columns={columns} dataSource={tableData} pagination={false} />
        </Card>
      )}
    </div>
  )
}

export default FeatureEngineering

