// 应用常量
export const APP_TITLE = import.meta.env.VITE_APP_TITLE || '银行风控智能体系统'

// 路由路径
export const ROUTES = {
  DASHBOARD: '/',
  FEATURE_ENGINEERING: '/feature',
  RULE_ENGINE: '/rule',
  MONITORING: '/monitoring',
  SETTINGS: '/settings',
} as const

// 菜单配置
export const MENU_ITEMS = [
  {
    key: ROUTES.DASHBOARD,
    label: '仪表盘',
    icon: 'DashboardOutlined',
  },
  {
    key: ROUTES.FEATURE_ENGINEERING,
    label: '特征工程',
    icon: 'DatabaseOutlined',
  },
  {
    key: ROUTES.RULE_ENGINE,
    label: '规则引擎',
    icon: 'ThunderboltOutlined',
  },
  {
    key: ROUTES.MONITORING,
    label: '监控中心',
    icon: 'MonitorOutlined',
  },
  {
    key: ROUTES.SETTINGS,
    label: '系统设置',
    icon: 'SettingOutlined',
  },
] as const

