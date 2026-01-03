import React from 'react'
import { Card } from 'antd'

interface MetricCardProps {
  title: string
  value: string | number
  unit?: string
  color?: string
  style?: React.CSSProperties
}

const MetricCard: React.FC<MetricCardProps> = ({
  title,
  value,
  unit,
  color = '#262626',
  style,
}) => {
  return (
    <Card
      style={{
        border: '1px solid #e8e8e8',
        borderRadius: 0,
        ...style,
      }}
      bodyStyle={{ padding: '16px' }}
    >
      <div style={{ fontSize: '14px', color: '#595959', marginBottom: '8px' }}>
        {title}
      </div>
      <div style={{ fontSize: '24px', fontWeight: 600, color }}>
        {value}
        {unit && <span style={{ fontSize: '14px', color: '#8c8c8c', marginLeft: '4px' }}>{unit}</span>}
      </div>
    </Card>
  )
}

export default MetricCard

