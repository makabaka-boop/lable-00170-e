# 四川富尔康电子科技有限公司官网

专业的电子元件贴片制造商官网系统，提供高精度 SMT 贴片加工服务。

## How to Run

### 使用 Docker Compose（推荐）

```bash
# 构建并启动所有服务
docker-compose up --build -d

# 查看服务状态
docker-compose ps

# 查看日志
docker-compose logs -f

# 停止服务
docker-compose down
```

### 访问地址

| 服务 | 地址 | 说明 |
|------|------|------|
| 公司官网（主入口） | http://localhost:8080 | 通过 Nginx 反向代理 |
| 后台管理 | http://localhost:8080/admin | 管理系统 |
| 后端 API | http://localhost:8080/api | API 接口 |
| 前端网站（直接访问） | http://localhost:8081 | 公司官网 |
| 后台管理（直接访问） | http://localhost:8082/admin/login | 管理系统 |

### 本地开发运行

#### 后端服务
```bash
cd backend
pip install -r requirements.txt
python app.py
```

#### 前端网站
```bash
cd frontend-web
npm install
npm run dev
```

#### 后台管理系统
```bash
cd frontend-admin
npm install
npm run dev
```

## Services

### 1. 后端 API 服务 (Backend)
- **技术栈**: Python + Flask + SQLAlchemy + SQLite
- **端口**: 5001
- **功能**:
  - RESTful API 接口
  - 数据库管理
  - 文件上传处理
  - CORS 跨域支持

### 2. 前端网站 (Frontend Web)
- **技术栈**: Vue 3 + Vite
- **端口**: 8081（外部映射）
- **功能**:
  - 公司官网展示
  - 产品展示
  - 服务介绍
  - 在线咨询表单
  - 响应式设计

### 3. 后台管理系统 (Frontend Admin)
- **技术栈**: Vue 3 + Element Plus + Vite
- **端口**: 8082（外部映射）
- **功能**:
  - 首页 Banner 编辑
  - 关于我们管理
  - 服务管理
  - 产品管理
  - 联系信息管理
  - 用户认证

### 4. Nginx 反向代理
- **端口**: 8080（主入口）
- **功能**:
  - 统一入口
  - API 路由转发
  - 静态文件服务
  - 负载均衡

## 测试账号

### 后台管理系统登录
- **用户名**: admin
- **密码**: admin123

## 题目内容

帮我写一个电子元件贴片工厂官网，PYTHON为后台，前后端分离WEB，前端资料，模块，照片，视频等等，都可以后台WEB端控制，要高端大气上档次，符合主流的官网，功能要齐全，也要很安全，公司名称 四川富尔康电子科技有限公司 ，代码要对，所有js、css、图片或者图标都帮我下载到文件夹里放好使用。

---

## 项目介绍

### 核心功能

#### 前端网站功能
- **首页展示**: 高端大气的首页设计，展示公司核心竞争力
- **产品中心**: 展示各类电子制造产品和解决方案
- **服务范围**: 详细介绍 SMT 贴片加工等核心服务
- **关于我们**: 公司介绍、团队信息、资质认证
- **在线咨询**: 客户可直接提交咨询信息
- **响应式设计**: 完美适配桌面、平板、手机等设备

#### 后台管理功能
- **内容管理**: 支持编辑首页、产品、服务等所有内容
- **图片管理**: 支持上传和管理产品图片
- **数据管理**: 完整的数据库管理功能
- **用户认证**: 安全的登录认证机制
- **实时更新**: 前端网站实时显示后台更新的内容

### 技术特点

1. **前后端分离**: 清晰的架构设计，便于维护和扩展
2. **跨平台支持**: Docker 镜像支持 ARM 和 X86 架构
3. **安全性**: 
   - CORS 跨域保护
   - 用户认证和授权
   - 表单验证
   - SQL 注入防护
4. **性能优化**:
   - 静态资源缓存
   - 数据库查询优化
   - 响应式图片加载
5. **易于部署**: 一键 Docker 部署，开箱即用

### 项目结构

```
fulkang-website/
├── backend/                 # 后端服务
│   ├── app.py              # Flask 应用主文件
│   ├── requirements.txt     # Python 依赖
│   ├── Dockerfile          # Docker 配置
│   └── instance/           # 数据库存储
├── frontend-web/           # 前端网站
│   ├── index.html          # 主页面
│   ├── src/
│   │   ├── components/     # Vue 组件
│   │   └── styles/         # CSS 样式
│   ├── package.json        # Node 依赖
│   └── Dockerfile          # Docker 配置
├── frontend-admin/         # 后台管理系统
│   ├── src/
│   │   ├── views/          # Vue 组件
│   │   ├── router/         # 路由配置
│   │   └── styles/         # 样式文件
│   ├── package.json        # Node 依赖
│   ├── vite.config.js      # Vite 配置
│   └── Dockerfile          # Docker 配置
├── docker-compose.yml      # Docker Compose 配置
├── nginx.conf              # Nginx 配置
├── .gitignore              # Git 忽略文件
└── README.md               # 项目文档
```

### 数据库设计

系统使用 SQLite 数据库，包含以下主要表：

- **hero**: 首页 Banner 数据
- **about**: 关于我们信息
- **services**: 服务列表
- **products**: 产品列表
- **contact**: 联系信息
- **contact_messages**: 客户咨询消息
- **settings**: 系统设置

### API 接口

#### 认证接口
- `POST /api/login` - 用户登录
- `POST /api/logout` - 用户登出

#### 内容接口
- `GET /api/hero` - 获取首页数据
- `PUT /api/hero` - 更新首页数据
- `GET /api/about` - 获取关于我们
- `PUT /api/about` - 更新关于我们
- `GET /api/services` - 获取服务列表
- `POST /api/services` - 创建服务
- `PUT /api/services/<id>` - 更新服务
- `DELETE /api/services/<id>` - 删除服务
- `GET /api/products` - 获取产品列表
- `POST /api/products` - 创建产品
- `PUT /api/products/<id>` - 更新产品
- `DELETE /api/products/<id>` - 删除产品
- `GET /api/contact` - 获取联系信息
- `PUT /api/contact` - 更新联系信息

#### 文件接口
- `POST /api/upload` - 上传文件
- `GET /uploads/<filename>` - 获取上传的文件

#### 消息接口
- `POST /api/contact-message` - 提交咨询消息
- `GET /api/contact-messages` - 获取所有消息

### 安全特性

1. **JWT认证**: 安全的Token认证机制，24小时有效期
2. **密码加密**: 使用PBKDF2-SHA256加密存储
3. **速率限制**: 防止暴力破解和DDoS攻击
4. **输入验证**: XSS和SQL注入防护
5. **CORS保护**: 限制跨域请求来源
6. **文件上传限制**: 限制文件大小和类型
7. **权限控制**: 基于角色的访问控制

## 文档

- [API文档](docs/API.md) - 完整的API接口说明
- [部署指南](docs/DEPLOYMENT.md) - 生产环境部署说明
- [架构文档](docs/ARCHITECTURE.md) - 系统架构设计

### 开发环境要求

- Python 3.11+
- Node.js 18+
- Docker 20.10+
- Docker Compose 2.0+

### 浏览器兼容性

- Chrome 90+
- Firefox 88+
- Safari 14+
- Edge 90+
- 移动浏览器（iOS Safari, Chrome Mobile）

### 许可证

本项目仅供四川富尔康电子科技有限公司使用。
