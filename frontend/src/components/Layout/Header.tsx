import React from 'react'
import { Layout, Typography, Space } from 'antd'
import { APP_TITLE } from '@/utils/constants'

const { Header: AntHeader } = Layout
const { Title } = Typography

const Header: React.FC = () => {
  return (
    <AntHeader
      style={{
        background: '#fff',
        borderBottom: '1px solid #e8e8e8',
        padding: '0 24px',
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'space-between',
      }}
    >
      <Space>
        <Title level={4} style={{ margin: 0, color: '#1890ff' }}>
          {APP_TITLE}
        </Title>
      </Space>
      <Space>
        <span style={{ color: '#8c8c8c', fontSize: '14px' }}>Demo 模式</span>
      </Space>
    </AntHeader>
  )
}

export default Header

