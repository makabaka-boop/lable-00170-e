# 系统架构文档

## 架构概览

```
┌─────────────────────────────────────────────────────────────────┐
│                         用户浏览器                               │
└─────────────────────────────────────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│                      Nginx 反向代理 (:8080)                      │
│  ┌─────────────┬─────────────┬─────────────┬─────────────────┐  │
│  │   /         │   /admin    │   /api      │   /uploads      │  │
│  │   前台网站   │   管理后台   │   API服务   │   静态文件       │  │
│  └─────────────┴─────────────┴─────────────┴─────────────────┘  │
└─────────────────────────────────────────────────────────────────┘
         │                │              │              │
         ▼                ▼              ▼              ▼
┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐
│ frontend-web│  │frontend-admin│  │   backend   │  │   uploads   │
│   Vue 3     │  │   Vue 3     │  │   Flask     │  │   静态文件   │
│   :8081     │  │   :8082     │  │   :5001     │  │             │
└─────────────┘  └─────────────┘  └─────────────┘  └─────────────┘
                                         │
                                         ▼
                                 ┌─────────────┐
                                 │   SQLite    │
                                 │  Database   │
                                 └─────────────┘
```

---

## 技术栈

### 前端
- **框架**: Vue 3
- **构建工具**: Vite
- **UI组件**: Element Plus (管理后台)
- **样式**: Less / CSS

### 后端
- **框架**: Flask 2.3
- **ORM**: Flask-SQLAlchemy
- **数据库**: SQLite (开发) / PostgreSQL (生产推荐)
- **认证**: JWT

### 部署
- **容器化**: Docker + Docker Compose
- **反向代理**: Nginx

---

## 目录结构

```
fulkang/
├── backend/                 # 后端服务
│   ├── app.py              # 应用入口
│   ├── config/             # 配置模块
│   ├── models/             # 数据模型
│   │   ├── user.py         # 用户模型
│   │   ├── hero.py         # 首页Banner
│   │   ├── service.py      # 服务
│   │   ├── product.py      # 产品
│   │   ├── about.py        # 关于我们
│   │   ├── contact.py      # 联系信息
│   │   └── contact_message.py  # 咨询消息
│   ├── routes/             # API路由
│   │   ├── auth.py         # 认证接口
│   │   ├── hero.py         # Hero接口
│   │   ├── services.py     # 服务接口
│   │   ├── products.py     # 产品接口
│   │   └── common.py       # 通用接口
│   ├── services/           # 业务逻辑
│   ├── utils/              # 工具模块
│   │   ├── logger.py       # 日志
│   │   ├── validators.py   # 输入验证
│   │   ├── rate_limiter.py # 速率限制
│   │   └── security.py     # 安全工具
│   └── uploads/            # 上传文件
│
├── frontend-web/           # 前台网站
│   └── src/
│       ├── components/     # Vue组件
│       ├── api/            # API调用
│       └── styles/         # 样式文件
│
├── frontend-admin/         # 管理后台
│   └── src/
│       ├── views/          # 页面视图
│       ├── router/         # 路由配置
│       └── store/          # 状态管理
│
├── docs/                   # 文档
│   ├── API.md              # API文档
│   ├── DEPLOYMENT.md       # 部署指南
│   └── ARCHITECTURE.md     # 架构文档
│
├── docker-compose.yml      # Docker编排
└── nginx.conf              # Nginx配置
```

---

## 数据模型

### User (用户)
| 字段 | 类型 | 说明 |
|------|------|------|
| id | Integer | 主键 |
| username | String(80) | 用户名 |
| email | String(120) | 邮箱 |
| password_hash | String(255) | 密码哈希 |
| role | String(20) | 角色 (admin/editor/viewer) |
| is_active | Boolean | 是否激活 |
| last_login | DateTime | 最后登录时间 |

### Hero (首页Banner)
| 字段 | 类型 | 说明 |
|------|------|------|
| id | Integer | 主键 |
| title | String(200) | 标题 |
| subtitle | Text | 副标题 |
| badge | String(50) | 徽章文字 |
| button1_text | String(50) | 按钮1文字 |
| button2_text | String(50) | 按钮2文字 |
| stat1_value | String(20) | 统计数据1 |
| stat2_value | String(20) | 统计数据2 |
| stat3_value | String(20) | 统计数据3 |

### Service (服务)
| 字段 | 类型 | 说明 |
|------|------|------|
| id | Integer | 主键 |
| title | String(100) | 标题 |
| description | Text | 描述 |

### Product (产品)
| 字段 | 类型 | 说明 |
|------|------|------|
| id | Integer | 主键 |
| name | String(100) | 名称 |
| description | Text | 描述 |
| image_url | String(500) | 图片URL |

### About (关于我们)
| 字段 | 类型 | 说明 |
|------|------|------|
| id | Integer | 主键 |
| intro | Text | 简介 |
| experience | String(20) | 经验年数 |
| clients | String(20) | 客户数量 |
| quality_rate | String(20) | 质量率 |
| response_time | String(20) | 响应时间 |
| media_type | String(10) | 媒体类型 (image/video) |
| media_url | String(500) | 媒体URL |

### Contact (联系信息)
| 字段 | 类型 | 说明 |
|------|------|------|
| id | Integer | 主键 |
| address | String(200) | 地址 |
| phone | String(50) | 电话 |
| email | String(100) | 邮箱 |
| work_time | String(100) | 工作时间 |
| wechat | String(50) | 微信 |
| qq | String(50) | QQ |

### ContactMessage (咨询消息)
| 字段 | 类型 | 说明 |
|------|------|------|
| id | Integer | 主键 |
| name | String(100) | 姓名 |
| email | String(100) | 邮箱 |
| phone | String(20) | 电话 |
| message | Text | 消息内容 |
| created_at | DateTime | 创建时间 |

---

## 安全机制

### 认证流程
```
1. 用户提交用户名密码
2. 后端验证凭据
3. 生成JWT Token (有效期24小时)
4. 前端存储Token
5. 后续请求携带Token
6. 后端验证Token有效性
```

### 安全特性
- **密码加密**: Werkzeug PBKDF2-SHA256
- **JWT认证**: 自定义实现，支持过期验证
- **速率限制**: 登录5次/分钟，普通接口60次/分钟
- **输入验证**: XSS/SQL注入防护
- **CORS配置**: 限制允许的来源

---

## API 路由映射

| 路由前缀 | 蓝图 | 说明 |
|----------|------|------|
| /api | auth_bp | 认证相关 |
| /api/hero | hero_bp | 首页Banner |
| /api/services | services_bp | 服务管理 |
| /api/products | products_bp | 产品管理 |
| /api | common_bp | 通用接口 |

---

## 扩展建议

### 数据库迁移
生产环境建议使用 PostgreSQL:
```python
DATABASE_URL=postgresql://user:pass@host:5432/fulkang
```

### 缓存层
添加 Redis 缓存热点数据:
```python
# 缓存产品列表
cache.set('products', products, timeout=300)
```

### 消息队列
使用 Celery 处理异步任务:
- 邮件发送
- 图片处理
- 数据导出

### 监控
- Prometheus + Grafana 监控
- Sentry 错误追踪
- ELK 日志分析
