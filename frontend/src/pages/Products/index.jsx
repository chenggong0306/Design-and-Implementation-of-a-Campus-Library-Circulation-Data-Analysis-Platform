import React, { useEffect, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { Card, Row, Col, Input, Select, Pagination, Spin, Tag, Empty } from 'antd';
import { ShoppingCartOutlined, EyeOutlined } from '@ant-design/icons';
import { productApi } from '../../api';
import './index.css';

const { Search } = Input;
const { Option } = Select;

const Products = () => {
  const navigate = useNavigate();
  const [products, setProducts] = useState([]);
  const [categories, setCategories] = useState([]);
  const [loading, setLoading] = useState(true);
  const [total, setTotal] = useState(0);
  const [params, setParams] = useState({
    page: 1,
    page_size: 12,
    category: null,
    keyword: null,
    sort_by: 'created_at',
    sort_order: 'desc'
  });

  useEffect(() => {
    fetchCategories();
  }, []);

  useEffect(() => {
    fetchProducts();
  }, [params]);

  const fetchCategories = async () => {
    try {
      const res = await productApi.getCategories();
      setCategories(res.data);
    } catch (error) {
      console.error('获取分类失败:', error);
    }
  };

  const fetchProducts = async () => {
    setLoading(true);
    try {
      const res = await productApi.getProducts(params);
      setProducts(res.data.items);
      setTotal(res.data.total);
    } catch (error) {
      console.error('获取商品失败:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleSearch = (value) => {
    setParams({ ...params, keyword: value || null, page: 1 });
  };

  const handleCategoryChange = (value) => {
    setParams({ ...params, category: value || null, page: 1 });
  };

  const handleSortChange = (value) => {
    const [sort_by, sort_order] = value.split('_');
    setParams({ ...params, sort_by, sort_order, page: 1 });
  };

  const handlePageChange = (page) => {
    setParams({ ...params, page });
  };

  const handleProductClick = (product) => {
    // 跳转到商品详情页
    navigate(`/product/${product.product_id}`);
  };

  return (
    <div className="products-page">
      <h1 className="page-title">商品列表</h1>
      
      {/* 筛选栏 */}
      <div className="filter-bar">
        <Search
          placeholder="搜索商品"
          onSearch={handleSearch}
          style={{ width: 250 }}
          allowClear
        />
        <Select
          placeholder="选择分类"
          onChange={handleCategoryChange}
          style={{ width: 150 }}
          allowClear
        >
          {categories.map(cat => (
            <Option key={cat} value={cat}>{cat}</Option>
          ))}
        </Select>
        <Select
          defaultValue="created_at_desc"
          onChange={handleSortChange}
          style={{ width: 150 }}
        >
          <Option value="created_at_desc">最新上架</Option>
          <Option value="price_asc">价格升序</Option>
          <Option value="price_desc">价格降序</Option>
          <Option value="comment_count_desc">评论最多</Option>
        </Select>
      </div>

      {/* 商品列表 */}
      {loading ? (
        <div className="loading"><Spin size="large" /></div>
      ) : products.length === 0 ? (
        <Empty description="暂无商品" />
      ) : (
        <>
          <Row gutter={[16, 16]}>
            {products.map(product => (
              <Col key={product.product_id} xs={24} sm={12} md={8} lg={6}>
                <Card
                  hoverable
                  className="product-card"
                  cover={
                    <img
                      alt={product.title}
                      src={product.image_url || 'https://via.placeholder.com/200'}
                      onError={(e) => { e.target.src = 'https://via.placeholder.com/200'; }}
                    />
                  }
                  onClick={() => handleProductClick(product)}
                >
                  <div className="product-title">{product.title}</div>
                  <div className="product-price">¥{product.price}</div>
                  <div className="product-info">
                    <Tag color="blue">{product.category}</Tag>
                    <span><EyeOutlined /> {product.comment_count}</span>
                  </div>
                  {product.shop_name && (
                    <div className="product-shop">{product.shop_name}</div>
                  )}
                </Card>
              </Col>
            ))}
          </Row>
          
          <div className="pagination">
            <Pagination
              current={params.page}
              pageSize={params.page_size}
              total={total}
              onChange={handlePageChange}
              showTotal={(total) => `共 ${total} 件商品`}
            />
          </div>
        </>
      )}
    </div>
  );
};

export default Products;

