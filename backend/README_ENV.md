# 环境变量配置说明

## 使用方法

1. 复制 `.env.example` 文件为 `.env`：
```bash
cp .env.example .env
```

2. 编辑 `.env` 文件，设置你的配置值

3. 应用会自动读取 `.env` 文件中的配置

## 配置项说明

### 数据库配置
- `DATABASE_URL`: 数据库连接字符串，默认为 `sqlite:///fulkang.db`

### 上传文件夹
- `UPLOAD_FOLDER`: 文件上传目录，默认为 `uploads`

### 安全配置
- `SECRET_KEY`: Flask应用的密钥，生产环境必须修改

### 认证配置
- `ADMIN_USERNAME`: 管理员用户名，默认为 `admin`
- `ADMIN_PASSWORD`: 管理员密码，默认为 `admin123`
  **⚠️ 生产环境必须修改此密码！**

### CORS配置
- `CORS_ORIGINS`: 允许的跨域来源，多个用逗号分隔，默认为 `*`（允许所有来源）

### 日志配置
- `LOG_LEVEL`: 日志级别（DEBUG, INFO, WARNING, ERROR），默认为 `INFO`
- `LOG_FILE`: 日志文件路径，默认为 `logs/app.log`
- `LOG_MAX_BYTES`: 单个日志文件最大字节数，默认为 `10485760` (10MB)
- `LOG_BACKUP_COUNT`: 保留的日志文件备份数量，默认为 `5`

## Docker环境变量

在 `docker-compose.yml` 中可以通过 `environment` 部分设置环境变量：

```yaml
environment:
  - ADMIN_USERNAME=your_username
  - ADMIN_PASSWORD=your_secure_password
  - SECRET_KEY=your_secret_key
```

## 安全建议

1. **永远不要**将 `.env` 文件提交到版本控制系统
2. **生产环境**必须修改以下配置：
   - `SECRET_KEY`
   - `ADMIN_USERNAME`
   - `ADMIN_PASSWORD`
3. 使用强密码，建议至少16个字符，包含大小写字母、数字和特殊字符
