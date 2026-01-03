import React from 'react'
import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom'
import { ConfigProvider } from 'antd'
import zhCN from 'antd/locale/zh_CN'
import ErrorBoundary from '@/components/Common/ErrorBoundary'
import AppLayout from '@/components/Layout/AppLayout'
import Dashboard from '@/pages/Dashboard'
import FeatureEngineering from '@/pages/FeatureEngineering'
import RuleEngine from '@/pages/RuleEngine'
import Monitoring from '@/pages/Monitoring'
import Settings from '@/pages/Settings'
import { ROUTES } from '@/utils/constants'
import '@/styles/global.less'

const App: React.FC = () => {
  return (
    <ErrorBoundary>
    <ConfigProvider
      locale={zhCN}
      theme={{
        token: {
          colorPrimary: '#1890ff',
          borderRadius: 0,
        },
        components: {
          Card: {
            boxShadow: 'none',
            borderRadius: 0,
          },
          Button: {
            boxShadow: 'none',
            borderRadius: 0,
          },
          Input: {
            boxShadow: 'none',
            borderRadius: 0,
          },
        },
      }}
    >
      <BrowserRouter>
        <Routes>
          <Route path="/" element={<AppLayout />}>
            <Route index element={<Dashboard />} />
            <Route path={ROUTES.FEATURE_ENGINEERING} element={<FeatureEngineering />} />
            <Route path={ROUTES.RULE_ENGINE} element={<RuleEngine />} />
            <Route path={ROUTES.MONITORING} element={<Monitoring />} />
            <Route path={ROUTES.SETTINGS} element={<Settings />} />
            <Route path="*" element={<Navigate to="/" replace />} />
          </Route>
        </Routes>
      </BrowserRouter>
    </ConfigProvider>
    </ErrorBoundary>
  )
}

export default App
