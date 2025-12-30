import React, { useEffect, useState } from 'react';
import { Row, Col, Card, Statistic, Spin } from 'antd';
import { ShoppingOutlined, TagsOutlined, DollarOutlined } from '@ant-design/icons';
import ReactECharts from 'echarts-for-react';
import { statsApi } from '../../api';
import './index.css';

const Dashboard = () => {
  const [stats, setStats] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchStats();
  }, []);

  const fetchStats = async () => {
    try {
      const res = await statsApi.getStats();
      setStats(res.data);
    } catch (error) {
      console.error('获取统计数据失败:', error);
    } finally {
      setLoading(false);
    }
  };

  // 分类饼图配置
  const getCategoryPieOption = () => ({
    title: { text: '商品分类分布', left: 'center' },
    tooltip: { trigger: 'item', formatter: '{b}: {c} ({d}%)' },
    series: [{
      type: 'pie',
      radius: ['40%', '70%'],
      data: stats?.category_stats?.map(item => ({
        name: item.category,
        value: item.count
      })) || []
    }]
  });

  // 价格分布柱状图配置
  const getPriceBarOption = () => ({
    title: { text: '价格区间分布', left: 'center' },
    tooltip: { trigger: 'axis' },
    xAxis: {
      type: 'category',
      data: stats?.price_distribution?.map(item => item.range) || []
    },
    yAxis: { type: 'value', name: '商品数量' },
    series: [{
      type: 'bar',
      data: stats?.price_distribution?.map(item => item.count) || [],
      itemStyle: {
        color: {
          type: 'linear',
          x: 0, y: 0, x2: 0, y2: 1,
          colorStops: [
            { offset: 0, color: '#1890ff' },
            { offset: 1, color: '#69c0ff' }
          ]
        }
      }
    }]
  });

  // 分类均价柱状图
  const getCategoryPriceOption = () => ({
    title: { text: '各分类平均价格', left: 'center' },
    tooltip: { trigger: 'axis' },
    xAxis: {
      type: 'category',
      data: stats?.category_stats?.map(item => item.category) || [],
      axisLabel: { rotate: 30 }
    },
    yAxis: { type: 'value', name: '平均价格(元)' },
    series: [{
      type: 'bar',
      data: stats?.category_stats?.map(item => item.avg_price.toFixed(2)) || [],
      itemStyle: { color: '#52c41a' }
    }]
  });

  if (loading) {
    return <div className="loading-container"><Spin size="large" /></div>;
  }

  return (
    <div className="dashboard">
      <h1 className="dashboard-title">电商数据可视化大屏</h1>
      
      {/* 统计卡片 */}
      <Row gutter={16} className="stats-row">
        <Col span={6}>
          <Card>
            <Statistic
              title="商品总数"
              value={stats?.total_products || 0}
              prefix={<ShoppingOutlined />}
              valueStyle={{ color: '#1890ff' }}
            />
          </Card>
        </Col>
        <Col span={6}>
          <Card>
            <Statistic
              title="分类数量"
              value={stats?.total_categories || 0}
              prefix={<TagsOutlined />}
              valueStyle={{ color: '#52c41a' }}
            />
          </Card>
        </Col>
        <Col span={6}>
          <Card>
            <Statistic
              title="平均价格"
              value={stats?.avg_price?.toFixed(2) || 0}
              prefix={<DollarOutlined />}
              suffix="元"
              valueStyle={{ color: '#faad14' }}
            />
          </Card>
        </Col>
        <Col span={6}>
          <Card>
            <Statistic
              title="价格范围"
              value={`${stats?.min_price?.toFixed(0) || 0} - ${stats?.max_price?.toFixed(0) || 0}`}
              prefix={<DollarOutlined />}
              suffix="元"
              valueStyle={{ color: '#f5222d' }}
            />
          </Card>
        </Col>
      </Row>

      {/* 图表区域 */}
      <Row gutter={16} className="charts-row">
        <Col span={12}>
          <Card>
            <ReactECharts option={getCategoryPieOption()} style={{ height: 350 }} />
          </Card>
        </Col>
        <Col span={12}>
          <Card>
            <ReactECharts option={getPriceBarOption()} style={{ height: 350 }} />
          </Card>
        </Col>
      </Row>

      <Row gutter={16} className="charts-row">
        <Col span={24}>
          <Card>
            <ReactECharts option={getCategoryPriceOption()} style={{ height: 350 }} />
          </Card>
        </Col>
      </Row>
    </div>
  );
};

export default Dashboard;

