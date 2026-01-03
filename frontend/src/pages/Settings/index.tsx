import React, { useEffect, useState } from 'react'
import { Card, Descriptions, Tag } from 'antd'
import { getSystemInfo, getHealthStatus } from '@/services/api'
import Loading from '@/components/Common/Loading'
import type { SystemInfo } from '@/types/api'

const Settings: React.FC = () => {
  const [systemInfo, setSystemInfo] = useState<SystemInfo | null>(null)
  const [healthStatus, setHealthStatus] = useState<any>(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    loadData()
  }, [])

  const loadData = async () => {
    try {
      const [info, health] = await Promise.all([
        getSystemInfo(),
        getHealthStatus(),
      ])
      setSystemInfo(info)
      setHealthStatus(health)
    } catch (error) {
      console.error('加载系统信息失败:', error)
    } finally {
      setLoading(false)
    }
  }

  if (loading) {
    return <Loading tip="加载系统信息..." />
  }

  return (
    <div>
      <h1 style={{ marginBottom: '24px', fontSize: '20px', fontWeight: 600 }}>系统设置</h1>

      <Card
        title="系统信息"
        style={{ marginBottom: '24px', border: '1px solid #e8e8e8', borderRadius: 0 }}
      >
        <Descriptions column={1} bordered>
          <Descriptions.Item label="系统名称">
            {systemInfo?.name}
          </Descriptions.Item>
          <Descriptions.Item label="版本">
            {systemInfo?.version}
          </Descriptions.Item>
          <Descriptions.Item label="状态">
            <Tag color={systemInfo?.status === 'running' ? 'success' : 'error'}>
              {systemInfo?.status}
            </Tag>
          </Descriptions.Item>
          <Descriptions.Item label="阶段">
            {systemInfo?.phase}
          </Descriptions.Item>
          <Descriptions.Item label="运行模式">
            <Tag color={systemInfo?.demo_mode ? 'blue' : 'green'}>
              {systemInfo?.demo_mode ? 'Demo 模式' : '生产模式'}
            </Tag>
          </Descriptions.Item>
          <Descriptions.Item label="健康状态">
            <Tag color={healthStatus?.status === 'healthy' ? 'success' : 'error'}>
              {healthStatus?.status}
            </Tag>
          </Descriptions.Item>
        </Descriptions>
      </Card>

      <Card
        title="环境信息"
        style={{ border: '1px solid #e8e8e8', borderRadius: 0 }}
      >
        <Descriptions column={1} bordered>
          <Descriptions.Item label="API 地址">
            {import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000'}
          </Descriptions.Item>
          <Descriptions.Item label="应用标题">
            {import.meta.env.VITE_APP_TITLE || '银行风控智能体系统'}
          </Descriptions.Item>
          <Descriptions.Item label="构建环境">
            {import.meta.env.MODE}
          </Descriptions.Item>
        </Descriptions>
      </Card>
    </div>
  )
}

export default Settings

