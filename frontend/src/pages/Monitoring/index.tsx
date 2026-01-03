import React, { useEffect, useState } from 'react'
import { Row, Col, Card, Space, Button } from 'antd'
import { ReloadOutlined } from '@ant-design/icons'
import { getBusinessMetrics, getSystemMetrics } from '@/services/monitoring'
import MetricCard from '@/components/Charts/MetricCard'
import Loading from '@/components/Common/Loading'
import { formatPercent, formatNumber, formatTime } from '@/utils/format'
import type { BusinessMetrics, SystemMetrics } from '@/types/monitoring'

const Monitoring: React.FC = () => {
  const [businessMetrics, setBusinessMetrics] = useState<BusinessMetrics | null>(null)
  const [systemMetrics, setSystemMetrics] = useState<SystemMetrics | null>(null)
  const [loading, setLoading] = useState(true)
  const [autoRefresh, setAutoRefresh] = useState(true)

  useEffect(() => {
    loadData()
    let interval: number | null = null
    if (autoRefresh) {
      interval = setInterval(loadData, 10000) // 每10秒刷新
    }
    return () => {
      if (interval) clearInterval(interval)
    }
  }, [autoRefresh])

  const loadData = async () => {
    try {
      setLoading(true)
      const [business, system] = await Promise.all([
        getBusinessMetrics(),
        getSystemMetrics(),
      ])
      setBusinessMetrics(business)
      setSystemMetrics(system)
    } catch (error) {
      console.error('加载监控数据失败:', error)
    } finally {
      setLoading(false)
    }
  }

  if (loading && !businessMetrics) {
    return <Loading tip="加载监控数据..." />
  }

  return (
    <div>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '24px' }}>
        <h1 style={{ margin: 0, fontSize: '20px', fontWeight: 600 }}>监控中心</h1>
        <Space>
          <Button
            icon={<ReloadOutlined />}
            onClick={loadData}
            loading={loading}
          >
            刷新
          </Button>
          <Button
            type={autoRefresh ? 'primary' : 'default'}
            onClick={() => setAutoRefresh(!autoRefresh)}
          >
            {autoRefresh ? '停止自动刷新' : '开启自动刷新'}
          </Button>
        </Space>
      </div>

      {/* 业务指标 */}
      <Card
        title="业务指标"
        style={{ marginBottom: '24px', border: '1px solid #e8e8e8', borderRadius: 0 }}
      >
        <Row gutter={[16, 16]}>
          <Col xs={24} sm={12} md={6}>
            <MetricCard
              title="交易总数"
              value={formatNumber(businessMetrics?.transaction_count || 0)}
              color="#1890ff"
            />
          </Col>
          <Col xs={24} sm={12} md={6}>
            <MetricCard
              title="风险拦截数"
              value={formatNumber(businessMetrics?.risk_intercept_count || 0)}
              color="#ff4d4f"
            />
          </Col>
          <Col xs={24} sm={12} md={6}>
            <MetricCard
              title="拦截率"
              value={formatPercent(businessMetrics?.intercept_rate || 0)}
              color="#faad14"
            />
          </Col>
          <Col xs={24} sm={12} md={6}>
            <MetricCard
              title="误报率"
              value={formatPercent(businessMetrics?.false_positive_rate || 0)}
              color="#52c41a"
            />
          </Col>
          <Col xs={24} sm={12} md={6}>
            <MetricCard
              title="漏报率"
              value={formatPercent(businessMetrics?.false_negative_rate || 0)}
              color="#ff4d4f"
            />
          </Col>
        </Row>
      </Card>

      {/* 系统指标 */}
      <Card
        title="系统指标"
        style={{ border: '1px solid #e8e8e8', borderRadius: 0 }}
      >
        <Row gutter={[16, 16]}>
          <Col xs={24} sm={12} md={6}>
            <MetricCard
              title="请求总数"
              value={formatNumber(systemMetrics?.request_count || 0)}
              color="#1890ff"
            />
          </Col>
          <Col xs={24} sm={12} md={6}>
            <MetricCard
              title="错误数"
              value={formatNumber(systemMetrics?.error_count || 0)}
              color="#ff4d4f"
            />
          </Col>
          <Col xs={24} sm={12} md={6}>
            <MetricCard
              title="平均响应时间"
              value={formatTime((systemMetrics?.avg_response_time || 0) * 1000)}
              color="#52c41a"
            />
          </Col>
          <Col xs={24} sm={12} md={6}>
            <MetricCard
              title="P99响应时间"
              value={formatTime((systemMetrics?.p99_response_time || 0) * 1000)}
              color="#faad14"
            />
          </Col>
          <Col xs={24} sm={12} md={6}>
            <MetricCard
              title="错误率"
              value={formatPercent(systemMetrics?.error_rate || 0)}
              color="#ff4d4f"
            />
          </Col>
          <Col xs={24} sm={12} md={6}>
            <MetricCard
              title="吞吐量"
              value={formatNumber(Number((systemMetrics?.throughput || 0).toFixed(2)))}
              unit="req/s"
              color="#1890ff"
            />
          </Col>
        </Row>
      </Card>
    </div>
  )
}

export default Monitoring

