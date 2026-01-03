import React from 'react'
import { Layout } from 'antd'
import { Outlet } from 'react-router-dom'
import Header from './Header'
import Sidebar from './Sidebar'

const { Content } = Layout

const AppLayout: React.FC = () => {
  return (
    <Layout style={{ minHeight: '100vh', display: 'flex', flexDirection: 'column' }}>
      <Header />
      <Layout style={{ flex: 1, display: 'flex' }}>
        <Sidebar />
        <Layout style={{ flex: 1, padding: '24px', display: 'flex', flexDirection: 'column' }}>
          <Content
            style={{
              background: '#fff',
              padding: '24px',
              minHeight: 280,
              flex: 1,
              overflow: 'auto',
            }}
          >
            <Outlet />
          </Content>
        </Layout>
      </Layout>
    </Layout>
  )
}

export default AppLayout

