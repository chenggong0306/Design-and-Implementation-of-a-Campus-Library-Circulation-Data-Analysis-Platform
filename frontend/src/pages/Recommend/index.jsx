import React, { useEffect, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { Card, Row, Col, Spin, Tag, Empty, Input, Button, message } from 'antd';
import { UserOutlined, FireOutlined, StarOutlined } from '@ant-design/icons';
import { recommendApi } from '../../api';
import './index.css';

const Recommend = () => {
  const navigate = useNavigate();
  const [recommendations, setRecommendations] = useState([]);
  const [hotProducts, setHotProducts] = useState([]);
  const [loading, setLoading] = useState(true);
  const [userId, setUserId] = useState('user_001');
  const [inputUserId, setInputUserId] = useState('user_001');

  useEffect(() => {
    fetchData();
  }, [userId]);

  const fetchData = async () => {
    setLoading(true);
    try {
      const [recRes, hotRes] = await Promise.all([
        recommendApi.getRecommendations(userId, 8),
        recommendApi.getHotProducts(8)
      ]);
      setRecommendations(recRes.data.recommendations || []);
      setHotProducts(hotRes.data || []);
    } catch (error) {
      console.error('获取推荐失败:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleChangeUser = () => {
    if (inputUserId.trim()) {
      setUserId(inputUserId.trim());
      message.success(`已切换到用户: ${inputUserId}`);
    }
  };

  const handleProductClick = (product) => {
    // 跳转到商品详情页
    navigate(`/product/${product.product_id}`);
  };

  const getAlgorithmTag = (algorithm) => {
    const colors = {
      content_based: 'blue',
      popularity: 'orange',
      popular_fallback: 'green'
    };
    const labels = {
      content_based: '猜你喜欢',
      popularity: '热门推荐',
      popular_fallback: '精选推荐'
    };
    return <Tag color={colors[algorithm]}>{labels[algorithm] || algorithm}</Tag>;
  };

  const ProductCard = ({ product, algorithm, showAlgorithm = false }) => (
    <Card
      hoverable
      className="recommend-card"
      cover={
        <img
          alt={product.title}
          src={product.image_url || 'https://via.placeholder.com/200'}
          onError={(e) => { e.target.src = 'https://via.placeholder.com/200'; }}
        />
      }
      onClick={() => handleProductClick(product)}
    >
      <div className="card-content">
        <div className="product-title">{product.title}</div>
        <div className="product-price">¥{product.price}</div>
        <div className="product-meta">
          <Tag color="cyan">{product.category}</Tag>
          {showAlgorithm && algorithm && getAlgorithmTag(algorithm)}
        </div>
      </div>
    </Card>
  );

  if (loading) {
    return <div className="loading"><Spin size="large" /></div>;
  }

  return (
    <div className="recommend-page">
      <h1 className="page-title"><StarOutlined /> 个性化推荐</h1>
      
      {/* 用户切换 */}
      <div className="user-section">
        <UserOutlined /> 当前用户：
        <Input
          value={inputUserId}
          onChange={(e) => setInputUserId(e.target.value)}
          style={{ width: 150 }}
          placeholder="输入用户ID"
        />
        <Button type="primary" onClick={handleChangeUser}>切换用户</Button>
      </div>

      {/* 个性化推荐 */}
      <div className="section">
        <h2><StarOutlined /> 为您推荐</h2>
        {recommendations.length === 0 ? (
          <Empty description="暂无个性化推荐，多浏览商品获取推荐吧~" />
        ) : (
          <Row gutter={[16, 16]}>
            {recommendations.map((rec, index) => (
              <Col key={index} xs={24} sm={12} md={8} lg={6}>
                <ProductCard 
                  product={rec.product} 
                  algorithm={rec.algorithm}
                  showAlgorithm={true}
                />
              </Col>
            ))}
          </Row>
        )}
      </div>

      {/* 热门商品 */}
      <div className="section">
        <h2><FireOutlined /> 热门商品</h2>
        {hotProducts.length === 0 ? (
          <Empty description="暂无热门商品" />
        ) : (
          <Row gutter={[16, 16]}>
            {hotProducts.map((product, index) => (
              <Col key={index} xs={24} sm={12} md={8} lg={6}>
                <ProductCard product={product} />
              </Col>
            ))}
          </Row>
        )}
      </div>
    </div>
  );
};

export default Recommend;

