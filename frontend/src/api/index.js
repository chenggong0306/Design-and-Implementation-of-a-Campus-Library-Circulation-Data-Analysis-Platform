import axios from 'axios';

const api = axios.create({
  baseURL: '/api',
  timeout: 10000,
});

// 商品相关API
export const productApi = {
  // 获取商品列表
  getProducts: (params) => api.get('/products', { params }),
  // 获取商品详情（MySQL基础信息）
  getProduct: (productId) => api.get(`/products/${productId}`),
  // 获取商品扩展详情（MongoDB：规格、图片、评论）
  getProductDetail: (productId) => api.get(`/products/${productId}/detail`),
  // 获取分类列表
  getCategories: () => api.get('/products/categories'),
};

// 用户行为API
export const behaviorApi = {
  // 记录用户行为
  createBehavior: (data) => api.post('/behaviors', data),
  // 获取用户行为历史
  getUserBehaviors: (userId) => api.get(`/behaviors/${userId}`),
};

// 推荐API
export const recommendApi = {
  // 获取个性化推荐
  getRecommendations: (userId, limit = 10) => 
    api.get(`/recommend/${userId}`, { params: { limit } }),
  // 获取热门商品
  getHotProducts: (limit = 10) => 
    api.get('/recommend/hot/products', { params: { limit } }),
};

// 统计API
export const statsApi = {
  // 获取统计数据
  getStats: () => api.get('/stats'),
};

export default api;

