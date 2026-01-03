import React from 'react'
import { Layout, Menu } from 'antd'
import { useNavigate, useLocation } from 'react-router-dom'
import {
  DashboardOutlined,
  DatabaseOutlined,
  ThunderboltOutlined,
  MonitorOutlined,
  SettingOutlined,
} from '@ant-design/icons'

const { Sider } = Layout

const Sidebar: React.FC = () => {
  const navigate = useNavigate()
  const location = useLocation()

  // 直接定义菜单项，确保所有项都能显示
  const menuItems = React.useMemo(() => [
    {
      key: '/',
      icon: <DashboardOutlined />,
      label: '仪表盘',
    },
    {
      key: '/feature',
      icon: <DatabaseOutlined />,
      label: '特征工程',
    },
    {
      key: '/rule',
      icon: <ThunderboltOutlined />,
      label: '规则引擎',
    },
    {
      key: '/monitoring',
      icon: <MonitorOutlined />,
      label: '监控中心',
    },
    {
      key: '/settings',
      icon: <SettingOutlined />,
      label: '系统设置',
    },
  ], [])

  const handleMenuClick = ({ key }: { key: string }) => {
    navigate(key)
  }

  // 确保选中正确的菜单项
  const selectedKey = location.pathname === '/' ? '/' : location.pathname

  return (
    <Sider
      width={200}
      style={{
        background: '#001529',
        borderRight: '1px solid #e8e8e8',
      }}
    >
      <Menu
        mode="inline"
        selectedKeys={[selectedKey]}
        items={menuItems}
        onClick={handleMenuClick}
        style={{
          height: '100%',
          borderRight: 0,
          background: '#001529',
        }}
        theme="dark"
      />
    </Sider>
  )
}

export default Sidebar

