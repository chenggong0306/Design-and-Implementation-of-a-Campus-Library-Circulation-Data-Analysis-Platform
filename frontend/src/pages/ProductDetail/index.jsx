import React, { useEffect, useState } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { Card, Row, Col, Spin, Tag, Button, Descriptions, message, Divider, Image, Table, List, Avatar, Tabs } from 'antd';
import {
  ShoppingCartOutlined,
  HeartOutlined,
  ArrowLeftOutlined,
  ShopOutlined,
  TagOutlined,
  UserOutlined
} from '@ant-design/icons';
import { productApi, behaviorApi } from '../../api';
import './index.css';

const ProductDetail = () => {
  const { productId } = useParams();
  const navigate = useNavigate();
  const [product, setProduct] = useState(null);
  const [detail, setDetail] = useState(null);  // MongoDB详情数据
  const [loading, setLoading] = useState(true);
  const [currentImage, setCurrentImage] = useState(0);
  const userId = 'user_001';

  useEffect(() => {
    fetchProduct();
    fetchDetail();
    recordView();
  }, [productId]);

  const fetchProduct = async () => {
    setLoading(true);
    try {
      const res = await productApi.getProduct(productId);
      setProduct(res.data);
    } catch (error) {
      console.error('获取商品详情失败:', error);
      message.error('商品不存在');
    } finally {
      setLoading(false);
    }
  };

  const fetchDetail = async () => {
    try {
      const res = await productApi.getProductDetail(productId);
      setDetail(res.data);
    } catch (error) {
      console.error('获取扩展详情失败:', error);
    }
  };

  const recordView = async () => {
    try {
      await behaviorApi.createBehavior({
        user_id: userId,
        product_id: productId,
        behavior_type: 'view'
      });
    } catch (error) {
      console.error('记录浏览行为失败:', error);
    }
  };

  const handleAction = async (actionType) => {
    try {
      await behaviorApi.createBehavior({
        user_id: userId,
        product_id: productId,
        behavior_type: actionType
      });
      const actionText = {
        cart: '已加入购物车',
        like: '已收藏',
        purchase: '购买成功'
      };
      message.success(actionText[actionType] || '操作成功');
    } catch (error) {
      message.error('操作失败');
    }
  };

  if (loading) {
    return <div className="loading"><Spin size="large" /></div>;
  }

  if (!product) {
    return (
      <div className="not-found">
        <h2>商品不存在</h2>
        <Button onClick={() => navigate('/products')}>返回商品列表</Button>
      </div>
    );
  }

  return (
    <div className="product-detail-page">
      <Button 
        icon={<ArrowLeftOutlined />} 
        onClick={() => navigate(-1)}
        className="back-btn"
      >
        返回
      </Button>

      <Card className="detail-card">
        <Row gutter={32}>
          {/* 商品图片 - 支持多图 */}
          <Col xs={24} md={10}>
            <div className="product-image-section">
              {/* 主图 */}
              <div className="main-image">
                <Image
                  src={
                    (detail?.images?.length > 0 ? detail.images[currentImage] : null) ||
                    product.image_url ||
                    'https://via.placeholder.com/400'
                  }
                  alt={product.title}
                  fallback="https://via.placeholder.com/400"
                />
              </div>
              {/* 缩略图列表 */}
              {detail?.images?.length > 1 && (
                <div className="thumbnail-list">
                  {detail.images.slice(0, 6).map((img, index) => (
                    <div
                      key={index}
                      className={`thumbnail ${currentImage === index ? 'active' : ''}`}
                      onClick={() => setCurrentImage(index)}
                    >
                      <img src={img} alt={`图片${index + 1}`} />
                    </div>
                  ))}
                </div>
              )}
            </div>
          </Col>

          {/* 商品信息 */}
          <Col xs={24} md={14}>
            <div className="product-info">
              <h1 className="product-title">{product.title}</h1>

              <div className="price-section">
                <span className="current-price">¥{product.price}</span>
                {product.original_price && product.original_price > product.price && (
                  <span className="original-price">¥{product.original_price}</span>
                )}
              </div>

              <Divider />

              <Descriptions column={1} className="product-desc">
                <Descriptions.Item label={<><TagOutlined /> 分类</>}>
                  <Tag color="blue">{product.category}</Tag>
                </Descriptions.Item>
                {product.brand && (
                  <Descriptions.Item label="品牌">
                    <Tag color="green">{product.brand}</Tag>
                  </Descriptions.Item>
                )}
                <Descriptions.Item label={<><ShopOutlined /> 店铺</>}>
                  {product.shop_name || '未知店铺'}
                </Descriptions.Item>
                <Descriptions.Item label="评论数">
                  {product.comment_count || 0} 条评论
                </Descriptions.Item>
              </Descriptions>

              <Divider />

              <div className="action-buttons">
                <Button type="primary" size="large" icon={<ShoppingCartOutlined />}
                  onClick={() => handleAction('cart')}>加入购物车</Button>
                <Button size="large" icon={<HeartOutlined />}
                  onClick={() => handleAction('like')}>收藏</Button>
                <Button type="primary" danger size="large"
                  onClick={() => handleAction('purchase')}>立即购买</Button>
              </div>
            </div>
          </Col>
        </Row>
      </Card>

      {/* 规格参数和评论 */}
      <Card className="detail-tabs-card" style={{ marginTop: 16 }}>
        <Tabs defaultActiveKey="specs" items={[
          {
            key: 'specs',
            label: '规格参数',
            children: detail?.specifications && Object.keys(detail.specifications).length > 0 ? (
              <Table
                dataSource={Object.entries(detail.specifications).map(([key, value], index) => ({
                  key: index, name: key, value: value
                }))}
                columns={[
                  { title: '参数名', dataIndex: 'name', key: 'name', width: '30%' },
                  { title: '参数值', dataIndex: 'value', key: 'value' }
                ]}
                pagination={false}
                size="small"
              />
            ) : <div className="no-data">暂无规格参数</div>
          },
          {
            key: 'comments',
            label: `用户评论 (${detail?.comments?.length || 0})`,
            children: detail?.comments?.length > 0 ? (
              <List
                itemLayout="horizontal"
                dataSource={detail.comments}
                renderItem={(item, index) => (
                  <List.Item key={index}>
                    <List.Item.Meta
                      avatar={<Avatar icon={<UserOutlined />} />}
                      title={item.user || '匿名用户'}
                      description={item.content}
                    />
                  </List.Item>
                )}
              />
            ) : <div className="no-data">暂无用户评论</div>
          }
        ]} />
      </Card>
    </div>
  );
};

export default ProductDetail;

