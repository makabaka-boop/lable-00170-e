// API 配置和服务

// 获取 API 基础 URL
const getApiBaseUrl = () => {
  // 优先使用环境变量
  if (import.meta.env.VITE_API_BASE_URL) {
    return import.meta.env.VITE_API_BASE_URL;
  }
  
  // 检查全局配置
  if (window.APP_CONFIG && window.APP_CONFIG.API_BASE_URL) {
    return window.APP_CONFIG.API_BASE_URL;
  }
  
  // 检查 meta 标签
  const metaTag = document.querySelector('meta[name="api-base-url"]');
  if (metaTag) {
    return metaTag.getAttribute('content');
  }
  
  // 默认使用相对路径
  return '/api';
};

const API_BASE_URL = getApiBaseUrl();

// 通用请求方法
const request = async (endpoint, options = {}) => {
  const url = `${API_BASE_URL}${endpoint}`;
  
  const defaultOptions = {
    headers: {
      'Content-Type': 'application/json',
    },
  };
  
  const response = await fetch(url, { ...defaultOptions, ...options });
  
  if (!response.ok) {
    throw new Error(`HTTP error! status: ${response.status}`);
  }
  
  return response.json();
};

// API 服务
export const api = {
  // Hero 数据
  getHero: () => request('/hero'),
  
  // About 数据
  getAbout: () => request('/about'),
  
  // Services 数据
  getServices: () => request('/services'),
  
  // Products 数据
  getProducts: () => request('/products'),
  
  // Contact 数据
  getContact: () => request('/contact'),
  
  // 提交联系表单
  submitContactMessage: (data) => request('/contact-message', {
    method: 'POST',
    body: JSON.stringify(data),
  }),
};

export default api;
