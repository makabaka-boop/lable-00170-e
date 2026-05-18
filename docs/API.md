# 富尔康 API 文档

## 概述

- **基础URL**: `http://localhost:5001/api`
- **认证方式**: JWT Bearer Token
- **响应格式**: JSON

## 认证

除了登录接口外，所有需要认证的接口都需要在请求头中携带 Token：

```
Authorization: Bearer <token>
```

---

## 认证接口

### POST /api/login
用户登录

**请求体**:
```json
{
  "username": "admin",
  "password": "Admin123"
}
```

**成功响应** (200):
```json
{
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "user": {
    "id": 1,
    "username": "admin",
    "email": "admin@fulkang.com",
    "role": "admin",
    "isActive": true
  },
  "expires_in": 86400
}
```

**错误响应** (401):
```json
{
  "error": "用户名或密码错误"
}
```

**速率限制**: 5次/分钟, 30次/小时

---

### POST /api/logout
用户登出

**成功响应** (200):
```json
{
  "message": "已退出登录"
}
```

---

## 用户管理接口

### GET /api/users
获取用户列表

**权限**: admin

**成功响应** (200):
```json
[
  {
    "id": 1,
    "username": "admin",
    "email": "admin@fulkang.com",
    "role": "admin",
    "isActive": true,
    "createdAt": "2026-01-20T10:00:00",
    "lastLogin": "2026-01-27T08:00:00"
  }
]
```

---

### POST /api/users
创建新用户

**权限**: admin

**请求体**:
```json
{
  "username": "newuser",
  "email": "newuser@example.com",
  "password": "Password123",
  "role": "editor"
}
```

**密码要求**:
- 至少8个字符
- 必须包含大写字母、小写字母和数字

**成功响应** (201):
```json
{
  "success": true,
  "user": { ... }
}
```

---

### PUT /api/users/{user_id}
更新用户信息

**权限**: admin

**请求体**:
```json
{
  "email": "newemail@example.com",
  "role": "viewer",
  "isActive": false
}
```

**角色选项**: `admin`, `editor`, `viewer`

---

### DELETE /api/users/{user_id}
删除用户

**权限**: admin (不能删除自己)

---

### PUT /api/users/{user_id}/password
修改密码

**权限**: 本人或admin

**请求体**:
```json
{
  "oldPassword": "OldPass123",
  "newPassword": "NewPass456"
}
```

---

## Hero (首页Banner) 接口

### GET /api/hero
获取首页Banner数据

**成功响应** (200):
```json
{
  "id": 1,
  "title": "专业SMT贴片加工服务",
  "subtitle": "20年行业经验...",
  "badge": "行业领先",
  "button1Text": "了解更多",
  "button2Text": "联系我们",
  "stat1Value": "20+",
  "stat2Value": "1000+",
  "stat3Value": "99.9%"
}
```

---

### PUT /api/hero
更新首页Banner

**请求体**:
```json
{
  "title": "新标题",
  "subtitle": "新副标题",
  "badge": "新徽章",
  "button1Text": "按钮1",
  "button2Text": "按钮2",
  "stat1Value": "25+",
  "stat2Value": "1500+",
  "stat3Value": "99.99%"
}
```

---

## 服务接口

### GET /api/services
获取所有服务

**成功响应** (200):
```json
[
  {
    "id": 1,
    "title": "SMT贴片加工",
    "description": "采用国际先进的贴片设备..."
  }
]
```

---

### POST /api/services
创建服务

**请求体**:
```json
{
  "title": "新服务",
  "description": "服务描述"
}
```

---

### PUT /api/services/{service_id}
更新服务

---

### DELETE /api/services/{service_id}
删除服务

---

## 产品接口

### GET /api/products
获取所有产品

**成功响应** (200):
```json
[
  {
    "id": 1,
    "name": "消费电子",
    "description": "手机、平板等消费类电子产品",
    "imageUrl": "/uploads/xxx.jpg"
  }
]
```

---

### POST /api/products
创建产品

**请求体**:
```json
{
  "name": "产品名称",
  "description": "产品描述",
  "imageUrl": "/uploads/xxx.jpg"
}
```

---

### PUT /api/products/{product_id}
更新产品

---

### DELETE /api/products/{product_id}
删除产品

---

## 关于我们接口

### GET /api/about
获取关于我们数据

**成功响应** (200):
```json
{
  "id": 1,
  "intro": "公司简介...",
  "experience": "20",
  "clients": "1000",
  "qualityRate": "99.9",
  "responseTime": "24",
  "mediaType": "image",
  "mediaUrl": "/uploads/xxx.jpg"
}
```

---

### PUT /api/about
更新关于我们

**请求体**:
```json
{
  "intro": "新简介",
  "experience": "25",
  "clients": "1500",
  "qualityRate": "99.99",
  "responseTime": "12",
  "mediaType": "video",
  "mediaUrl": "/uploads/xxx.mp4"
}
```

---

## 联系信息接口

### GET /api/contact
获取联系信息

---

### PUT /api/contact
更新联系信息

**请求体**:
```json
{
  "address": "公司地址",
  "phone": "联系电话",
  "email": "contact@fulkang.com",
  "workTime": "周一至周五 9:00-18:00",
  "wechat": "微信号",
  "qq": "QQ号"
}
```

---

## 咨询消息接口

### POST /api/contact-message
提交咨询消息 (公开接口)

**请求体**:
```json
{
  "name": "张三",
  "email": "zhangsan@example.com",
  "phone": "13800138000",
  "message": "咨询内容..."
}
```

---

### GET /api/contact-messages
获取所有咨询消息

---

### GET /api/contact-messages/{message_id}
获取单个消息详情

---

### DELETE /api/contact-messages/{message_id}
删除咨询消息

---

## 文件上传接口

### POST /api/upload
上传文件

**请求**: `multipart/form-data`
- `file`: 文件

**支持格式**:
- 图片: jpg, jpeg, png, gif, webp, svg
- 视频: mp4, webm, ogg, mov

**成功响应** (201):
```json
{
  "message": "文件上传成功",
  "url": "/uploads/20260127120000_filename.jpg",
  "filename": "20260127120000_filename.jpg",
  "type": "image"
}
```

---

## 系统设置接口

### GET /api/settings
获取系统设置

---

### PUT /api/settings
更新系统设置

**请求体**:
```json
{
  "siteTitle": "富尔康电子",
  "siteDesc": "专业SMT贴片加工服务商",
  "icp": "粤ICP备XXXXXXXX号"
}
```

---

## 健康检查

### GET /api/health
服务健康检查

**成功响应** (200):
```json
{
  "status": "ok",
  "message": "服务器运行正常"
}
```

---

## 错误码说明

| 状态码 | 说明 |
|--------|------|
| 200 | 成功 |
| 201 | 创建成功 |
| 400 | 请求参数错误 |
| 401 | 未认证或认证失败 |
| 403 | 权限不足 |
| 404 | 资源不存在 |
| 429 | 请求过于频繁 |
| 500 | 服务器内部错误 |

---

## 速率限制

- 普通接口: 60次/分钟, 1000次/小时
- 登录接口: 5次/分钟, 30次/小时

超出限制返回 429 状态码：
```json
{
  "error": "请求过于频繁，请稍后再试",
  "retry_after": 60
}
```
