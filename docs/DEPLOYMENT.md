# 生产环境部署指南

## 系统要求

- Docker 20.10+
- Docker Compose 2.0+
- 2GB+ RAM
- 10GB+ 磁盘空间

---

## 快速部署

### 1. 克隆项目
```bash
git clone <repository-url>
cd fulkang
```

### 2. 配置环境变量
```bash
cp backend/.env.example backend/.env
```

编辑 `backend/.env`:
```env
# 数据库 (生产环境建议使用 PostgreSQL/MySQL)
DATABASE_URL=sqlite:///fulkang.db

# 安全配置 (必须修改!)
SECRET_KEY=your-super-secret-key-change-this-in-production
ADMIN_USERNAME=admin
ADMIN_PASSWORD=YourStrongPassword123!

# CORS配置
CORS_ORIGINS=https://yourdomain.com,https://admin.yourdomain.com

# 日志
LOG_LEVEL=WARNING
```

### 3. 启动服务
```bash
docker-compose up -d --build
```

### 4. 验证部署
```bash
# 检查容器状态
docker-compose ps

# 检查后端健康
curl http://localhost:5001/api/health
```

---

## 服务端口

| 服务 | 端口 | 说明 |
|------|------|------|
| Nginx | 8080 | 反向代理入口 |
| 前台网站 | 8081 | 用户访问页面 |
| 管理后台 | 8082 | 管理系统 |
| 后端API | 5001 | API服务 |

---

## HTTPS 配置

### 方式一：使用 Let's Encrypt (推荐)

1. 安装 certbot:
```bash
apt install certbot
```

2. 获取证书:
```bash
certbot certonly --standalone -d yourdomain.com -d admin.yourdomain.com
```

3. 修改 `nginx.conf`:
```nginx
server {
    listen 443 ssl http2;
    server_name yourdomain.com;
    
    ssl_certificate /etc/letsencrypt/live/yourdomain.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/yourdomain.com/privkey.pem;
    
    # SSL 安全配置
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_ciphers ECDHE-ECDSA-AES128-GCM-SHA256:ECDHE-RSA-AES128-GCM-SHA256;
    ssl_prefer_server_ciphers off;
    ssl_session_cache shared:SSL:10m;
    
    # HSTS
    add_header Strict-Transport-Security "max-age=31536000" always;
    
    location / {
        proxy_pass http://frontend-web:80;
    }
    
    location /api {
        proxy_pass http://backend:5001;
    }
}

# HTTP 重定向到 HTTPS
server {
    listen 80;
    server_name yourdomain.com;
    return 301 https://$server_name$request_uri;
}
```

4. 设置自动续期:
```bash
crontab -e
# 添加:
0 0 1 * * certbot renew --quiet && docker-compose restart nginx
```

### 方式二：使用云服务商 SSL

如果使用阿里云、腾讯云等，可以在负载均衡层配置 SSL 证书。

---

## 安全加固

### 1. 修改默认密码
```bash
# 登录后立即修改管理员密码
# 密码要求: 8位以上，包含大小写字母和数字
```

### 2. 配置防火墙
```bash
# 只开放必要端口
ufw allow 80/tcp
ufw allow 443/tcp
ufw enable
```

### 3. 限制数据库访问
生产环境建议使用独立数据库服务器，不要暴露数据库端口。

### 4. 定期备份
```bash
# 备份数据库
docker exec fulkang-backend cp /app/instance/fulkang.db /app/backups/

# 备份上传文件
tar -czf uploads_backup.tar.gz backend/uploads/
```

---

## 性能优化

### 1. 启用 Gzip 压缩
在 nginx.conf 中添加:
```nginx
gzip on;
gzip_types text/plain text/css application/json application/javascript;
gzip_min_length 1000;
```

### 2. 静态资源缓存
```nginx
location ~* \.(js|css|png|jpg|jpeg|gif|ico|svg)$ {
    expires 30d;
    add_header Cache-Control "public, immutable";
}
```

### 3. 数据库优化
生产环境建议迁移到 PostgreSQL:
```env
DATABASE_URL=postgresql://user:password@db-host:5432/fulkang
```

---

## 监控与日志

### 查看日志
```bash
# 所有服务日志
docker-compose logs -f

# 单个服务日志
docker-compose logs -f backend

# 应用日志
docker exec fulkang-backend tail -f /app/logs/app.log
```

### 健康检查
```bash
# 定时检查服务状态
curl -f http://localhost:5001/api/health || echo "Backend down!"
```

---

## 故障排查

### 服务无法启动
```bash
# 查看详细日志
docker-compose logs backend

# 检查端口占用
lsof -i :5001
```

### 数据库连接失败
```bash
# 进入容器检查
docker exec -it fulkang-backend sh
python -c "from models.db import db; print('DB OK')"
```

### 文件上传失败
```bash
# 检查目录权限
docker exec fulkang-backend ls -la /app/uploads
```

---

## 更新部署

```bash
# 拉取最新代码
git pull

# 重新构建并启动
docker-compose up -d --build

# 如果有数据库迁移
docker exec fulkang-backend flask db upgrade
```

---

## 回滚

```bash
# 回滚到指定版本
git checkout <commit-hash>
docker-compose up -d --build
```
