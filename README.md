# AI工具箱 MVP 后端

基于FastAPI和fastapi-amis-admin构建的AI工具箱后端服务。

## 项目简介

AI工具箱是一个提供多种AI能力的平台,MVP版本首先实现**AI图片去水印**功能。

### 核心特性

- ✅ 微信小程序登录认证
- ✅ 文件上传与管理
- ✅ 异步任务处理
- ✅ AI去水印服务集成(支持第三方API)
- ✅ fastapi-amis-admin后台管理
- ✅ 用户/工具/任务/文件全生命周期管理

## 技术栈

- **后端框架**: FastAPI
- **后台管理**: fastapi-amis-admin
- **数据库**: MySQL/SQLite (异步)
- **ORM**: SQLAlchemy 2.0
- **认证**: JWT
- **异步任务**: FastAPI BackgroundTasks + Worker循环

## 项目结构

```
ai_toolbox/
├── app/
│   ├── main.py                    # 应用入口
│   ├── core/                      # 核心配置
│   │   ├── config.py              # 应用配置
│   │   ├── database.py            # 数据库连接
│   │   └── security.py            # 安全认证
│   ├── models/                    # 数据库模型
│   │   ├── user.py                # 用户模型
│   │   ├── tool.py                # 工具模型
│   │   ├── task_record.py         # 任务记录
│   │   ├── file_record.py         # 文件记录
│   │   ├── system_config.py       # 系统配置
│   │   └── admin_user.py          # 管理员
│   ├── schemas/                   # Pydantic schemas
│   ├── api/v1/                    # API路由
│   │   ├── auth.py                # 认证接口
│   │   ├── user.py                # 用户接口
│   │   ├── tools.py               # 工具接口
│   │   ├── files.py               # 文件接口
│   │   └── watermark.py           # 去水印接口
│   ├── services/                  # 业务服务
│   │   ├── auth_service.py        # 认证服务
│   │   ├── file_service.py        # 文件服务
│   │   ├── task_service.py        # 任务服务
│   │   └── watermark_service.py   # 去水印服务
│   ├── admin/                     # 后台管理
│   │   ├── site.py                # Admin站点
│   │   ├── user_admin.py          # 用户管理
│   │   ├── tool_admin.py          # 工具管理
│   │   ├── task_admin.py          # 任务管理
│   │   └── file_admin.py          # 文件管理
│   └── workers/                   # 异步Worker
│       └── watermark_worker.py    # 去水印Worker
├── uploads/                       # 文件上传目录
├── .env                           # 环境变量
├── .env.example                   # 环境变量示例
├── requirements.txt               # 依赖包
└── README.md
```

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置环境变量

复制`.env.example`为`.env`并修改配置:

```bash
cp .env.example .env
```

主要配置项:
- `DATABASE_URL`: 数据库连接地址
- `REDIS_URL`: Redis连接地址(可选)
- `SECRET_KEY`: JWT密钥
- `WATERMARK_API_URL`: 去水印API地址
- `WATERMARK_API_KEY`: 去水印API密钥

### 3. 启动服务

```bash
python -m app.main
```

或使用uvicorn:

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 4. 访问服务

- **API文档**: http://localhost:8000/docs
- **备用文档**: http://localhost:8000/redoc
- **后台管理**: http://localhost:8000/admin
- **健康检查**: http://localhost:8000/health

## API接口

### 认证相关

- `POST /api/v1/auth/login` - 微信登录

### 用户相关

- `GET /api/v1/user/profile` - 获取用户信息

### 工具相关

- `GET /api/v1/tools` - 获取工具列表
- `GET /api/v1/tools/recommended` - 获取推荐工具

### 文件相关

- `POST /api/v1/files/upload` - 上传文件

### 去水印任务

- `POST /api/v1/watermark/tasks` - 创建去水印任务
- `GET /api/v1/watermark/tasks/{task_id}` - 查询任务状态

## 数据库模型

### User (用户表)
- id, openid, nickname, avatar, status, free_quota

### Tool (工具表)
- id, code, name, icon, description, is_enabled, is_recommended, sort, daily_free_limit

### TaskRecord (任务记录表)
- id, user_id, tool_code, source_file_id, mask_file_id, result_file_id, status, error_message

### FileRecord (文件记录表)
- id, user_id, file_type, file_url, file_size, width, height

### SystemConfig (系统配置表)
- id, config_key, config_value, description

## 后台管理

fastapi-amis-admin提供完整的后台管理功能:

- ✅ 用户管理 - 查看/编辑用户信息,调整免费次数
- ✅ 工具管理 - 工具上下架,配置推荐,设置免费次数
- ✅ 任务管理 - 查看任务状态,处理时间,失败原因
- ✅ 文件管理 - 查看上传的文件记录

## 开发计划

### Phase 1: 骨架搭建 ✅
- [x] FastAPI初始化
- [x] fastapi-amis-admin挂载
- [x] 数据库接入
- [x] 基础表创建

### Phase 2: 前台闭环 ✅
- [x] 用户登录
- [x] 文件上传
- [x] 任务创建
- [x] 异步处理
- [x] 结果查询

### Phase 3: 后台闭环 ✅
- [x] 用户管理
- [x] 工具管理
- [x] 任务记录
- [x] 文件管理

### Phase 4: 上线准备 🚧
- [ ] 日志完善
- [ ] 错误处理优化
- [ ] 性能优化
- [ ] 第三方AI服务集成测试

## 注意事项

1. **MVP阶段使用SQLite**,生产环境建议切换到MySQL
2. **去水印API需要配置真实的第三方服务**,当前为示例代码
3. **微信登录已简化处理**,实际需要对接微信开放平台
4. **免费次数为每日重置逻辑**,需要在生产环境实现定时任务

## License

MIT
