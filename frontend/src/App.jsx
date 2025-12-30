import { BrowserRouter as Router, Routes, Route, Link, useLocation } from 'react-router-dom';
import { Layout, Menu } from 'antd';
import {
  DashboardOutlined,
  ShoppingOutlined,
  StarOutlined
} from '@ant-design/icons';
import Dashboard from './pages/Dashboard';
import Products from './pages/Products';
import ProductDetail from './pages/ProductDetail';
import Recommend from './pages/Recommend';
import './App.css';

const { Header, Content, Footer } = Layout;

const AppContent = () => {
  const location = useLocation();

  const menuItems = [
    { key: '/', icon: <DashboardOutlined />, label: <Link to="/">数据大屏</Link> },
    { key: '/products', icon: <ShoppingOutlined />, label: <Link to="/products">商品列表</Link> },
    { key: '/recommend', icon: <StarOutlined />, label: <Link to="/recommend">个性推荐</Link> },
  ];

  return (
    <Layout className="app-layout">
      <Header className="app-header">
        <div className="logo">电商智能推荐系统</div>
        <Menu
          theme="dark"
          mode="horizontal"
          selectedKeys={[location.pathname]}
          items={menuItems}
          className="nav-menu"
        />
      </Header>
      <Content className="app-content">
        <Routes>
          <Route path="/" element={<Dashboard />} />
          <Route path="/products" element={<Products />} />
          <Route path="/product/:productId" element={<ProductDetail />} />
          <Route path="/recommend" element={<Recommend />} />
        </Routes>
      </Content>
      <Footer className="app-footer">
        电商智能推荐系统 ©2024 Created for Course Project
      </Footer>
    </Layout>
  );
};

function App() {
  return (
    <Router>
      <AppContent />
    </Router>
  );
}

export default App;
