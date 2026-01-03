import React, { useEffect, useState } from 'react'
import { Row, Col, Card, Space, Tag, Spin } from 'antd'
import { getSystemInfo, getHealthStatus } from '@/services/api'
import { getBusinessMetrics, getSystemMetrics } from '@/services/monitoring'
import MetricCard from '@/components/Charts/MetricCard'
import Loading from '@/components/Common/Loading'
import { formatPercent, formatNumber, formatTime } from '@/utils/format'
import type { SystemInfo } from '@/types/api'
import type { BusinessMetrics, SystemMetrics } from '@/types/monitoring'

const Dashboard: React.FC = () => {
  const [systemInfo, setSystemInfo] = useState<SystemInfo | null>(null)
  const [healthStatus, setHealthStatus] = useState<any>(null)
  const [businessMetrics, setBusinessMetrics] = useState<BusinessMetrics | null>(null)
  const [systemMetrics, setSystemMetrics] = useState<SystemMetrics | null>(null)
  const [loading, setLoading] = useState(true)
  const [apiConnected, setApiConnected] = useState(false)

  useEffect(() => {
    loadData()
    // 每30秒刷新一次数据
    const interval = setInterval(loadData, 30000)
    // 设置超时，5秒后强制显示内容
    const timeout = setTimeout(() => {
      setLoading((prevLoading) => {
        if (prevLoading) {
          // 如果还在加载，设置默认值并停止加载
          setSystemInfo((prevInfo) => {
            if (!prevInfo) {
              return {
                name: '银行风控智能体系统',
                version: '1.0.0',
                status: 'unknown',
                phase: 'MVP',
                demo_mode: true,
              }
            }
            return prevInfo
          })
          setHealthStatus((prevHealth) => {
            if (!prevHealth) {
              return { status: 'unknown', demo_mode: true }
            }
            return prevHealth
          })
          return false
        }
        return prevLoading
      })
    }, 5000)
    
    return () => {
      clearInterval(interval)
      clearTimeout(timeout)
    }
  }, [])

  const loadData = async () => {
    try {
      setLoading(true)
      const [info, health, business, system] = await Promise.allSettled([
        getSystemInfo(),
        getHealthStatus(),
        getBusinessMetrics(),
        getSystemMetrics(),
      ])
      
      // 处理系统信息
      if (info.status === 'fulfilled') {
        setSystemInfo(info.value)
        setApiConnected(true)
      } else {
        console.error('加载系统信息失败:', info.reason)
        // 设置默认值
        setSystemInfo({
          name: '银行风控智能体系统',
          version: '1.0.0',
          status: 'unknown',
          phase: 'MVP',
          demo_mode: true,
        })
        setApiConnected(false)
      }
      
      // 处理健康状态
      if (health.status === 'fulfilled') {
        setHealthStatus(health.value)
      } else {
        console.error('加载健康状态失败:', health.reason)
        setHealthStatus({ status: 'unknown', demo_mode: true })
      }
      
      // 处理业务指标
      if (business.status === 'fulfilled') {
        setBusinessMetrics(business.value)
      } else {
        console.error('加载业务指标失败:', business.reason)
        setBusinessMetrics(null)
      }
      
      // 处理系统指标
      if (system.status === 'fulfilled') {
        setSystemMetrics(system.value)
      } else {
        console.error('加载系统指标失败:', system.reason)
        setSystemMetrics(null)
      }
    } catch (error) {
      console.error('加载数据失败:', error)
    } finally {
      setLoading(false)
    }
  }

  // 显示加载状态（仅在初始加载且没有数据时）
  if (loading && !systemInfo) {
    return <Loading tip="加载系统信息..." />
  }

  // 确保至少有一个默认值
  const displaySystemInfo = systemInfo || {
    name: '银行风控智能体系统',
    version: '1.0.0',
    status: 'unknown',
    phase: 'MVP',
    demo_mode: true,
  }

  const displayHealthStatus = healthStatus || { status: 'unknown', demo_mode: true }

  return (
    <div>
      <h1 style={{ marginBottom: '24px', fontSize: '20px', fontWeight: 600 }}>系统概览</h1>
      
      {/* API 连接提示 */}
      {!apiConnected && (
        <div style={{ 
          marginBottom: '24px', 
          padding: '12px', 
          background: '#fffbe6', 
          border: '1px solid #ffe58f',
          borderRadius: 0
        }}>
          <div style={{ color: '#ad6800', fontSize: '14px' }}>
            ⚠️ 无法连接到后端服务，当前显示为演示数据。请确保后端服务已启动（http://localhost:8000）
          </div>
        </div>
      )}

      {/* 系统信息卡片 */}
      <Card
        title="系统信息"
        style={{ marginBottom: '24px', border: '1px solid #e8e8e8', borderRadius: 0 }}
      >
        <Row gutter={[16, 16]}>
          <Col xs={24} sm={12} md={6}>
            <div>
              <div style={{ fontSize: '14px', color: '#595959', marginBottom: '4px' }}>系统名称</div>
              <div style={{ fontSize: '16px', fontWeight: 500 }}>{displaySystemInfo.name}</div>
            </div>
          </Col>
          <Col xs={24} sm={12} md={6}>
            <div>
              <div style={{ fontSize: '14px', color: '#595959', marginBottom: '4px' }}>版本</div>
              <div style={{ fontSize: '16px', fontWeight: 500 }}>{displaySystemInfo.version}</div>
            </div>
          </Col>
          <Col xs={24} sm={12} md={6}>
            <div>
              <div style={{ fontSize: '14px', color: '#595959', marginBottom: '4px' }}>状态</div>
              <div>
                <Tag color={displayHealthStatus.status === 'healthy' ? 'success' : 'error'}>
                  {displaySystemInfo.status}
                </Tag>
              </div>
            </div>
          </Col>
          <Col xs={24} sm={12} md={6}>
            <div>
              <div style={{ fontSize: '14px', color: '#595959', marginBottom: '4px' }}>阶段</div>
              <div style={{ fontSize: '16px', fontWeight: 500 }}>{displaySystemInfo.phase}</div>
            </div>
          </Col>
        </Row>
      </Card>

      {/* 业务指标 */}
      <h2 style={{ marginBottom: '16px', fontSize: '16px', fontWeight: 600 }}>业务指标</h2>
      <Row gutter={[16, 16]} style={{ marginBottom: '24px' }}>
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
      </Row>

      {/* 系统指标 */}
      <h2 style={{ marginBottom: '16px', fontSize: '16px', fontWeight: 600 }}>系统指标</h2>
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
      </Row>
    </div>
  )
}

export default Dashboard

