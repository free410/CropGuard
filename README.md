# CropGuard - AI 农作物病虫害识别系统

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-blue.svg" alt="Python">
  <img src="https://img.shields.io/badge/FastAPI-0.109-green.svg" alt="FastAPI">
  <img src="https://img.shields.io/badge/Vue-3.4-brightgreen.svg" alt="Vue">
  <img src="https://img.shields.io/badge/PyTorch-2.2-orange.svg" alt="PyTorch">
  <img src="https://img.shields.io/badge/MySQL-8.0-blue.svg" alt="MySQL">
</p>

---

## 目录

- [项目介绍](#项目介绍)
- [功能模块](#功能模块)
- [技术架构](#技术架构)
- [技术栈详解](#技术栈详解)
- [项目结构](#项目结构)
- [数据库设计](#数据库设计)
- [AI 识别模块](#ai-识别模块)
- [部署指南](#部署指南)
- [开发指南](#开发指南)
- [API 接口文档](#api-接口文档)

---

## 项目介绍

**CropGuard** 是一款基于人工智能的农作物病虫害识别与管理平台，为农业生产者提供精准、高效的病虫害诊断与防治建议。

### 核心能力

- **AI 智能识别**：基于深度学习模型，对上传的作物叶片图片进行病虫害识别，覆盖 10+ 种作物、53 种病虫害类别
- **病虫害知识库**：收录常见病害的症状、病因、预防及治疗方案，供用户查阅学习
- **用药推荐**：根据识别结果自动推荐对应农药及使用方法
- **产量管理**：记录各作物的产量数据，分析产量趋势与影响因素
- **病虫害预警**：系统根据历史数据和环境因素发出病虫害风险预警
- **农事日历**：管理农事活动安排，合理规划生产任务

---

## 功能模块

### 智能识别

| 模块 | 功能说明 |
|------|---------|
| 首页仪表盘 | 展示识别统计、近期记录、预警信息概览 |
| 病虫害识别 | 上传图片，AI 自动识别病虫害并返回结果与建议 |
| 历史记录 | 查看个人所有识别记录，支持搜索与筛选 |
| 病害知识库 | 浏览/搜索病害知识，含症状、病因、防治措施 |

### 分析与预警

| 模块 | 功能说明 |
|------|---------|
| 病虫害预警 | 查看系统推送的病虫害风险预警（高/中/低风险） |
| 数据分析 | 多维度统计分析：识别趋势、作物分布、病害排名等 |
| 用药推荐 | 根据病害名称推荐农药及使用方法 |
| 反馈纠错 | 用户对识别结果进行纠错反馈，系统持续优化 |

### 生产管理

| 模块 | 功能说明 |
|------|---------|
| 产量记录 | 记录作物产量数据，统计总产量与趋势 |
| 农事日历 | 添加/管理农事活动与待办事项 |
| 地块管理 | 登记各地块信息（名称、面积、位置、当前作物等） |

### 个人与系统

| 模块 | 功能说明 |
|------|---------|
| 消息通知 | 系统消息推送与查看 |
| 我的收藏 | 收藏病害知识或识别记录 |
| 个人中心 | 修改个人信息、修改密码、退出登录 |
| 用户管理 | 管理员查看/管理所有用户（仅管理员） |
| 操作日志 | 管理员查看所有操作日志（仅管理员） |

---

## 技术架构

```
┌─────────────────────────────────────────────────────┐
│                    前端 (Vue 3)                      │
│  Element Plus + ECharts + Pinia + Vue Router        │
└──────────────────────┬──────────────────────────────┘
                       │  HTTP / REST API
                       │  (Vite Proxy → FastAPI)
┌──────────────────────▼──────────────────────────────┐
│                  后端 (FastAPI)                       │
│                                                      │
│  ┌──────────┐  ┌──────────┐  ┌──────────────┐      │
│  │ 路由层   │  │ 服务层   │  │ 中间件层     │      │
│  │ Routers  │  │ Services │  │ Auth / CORS  │      │
│  └────┬─────┘  └────┬─────┘  └──────────────┘      │
│       │             │                               │
│  ┌────▼─────────────▼─────┐                       │
│  │     业务逻辑层 / Models  │                       │
│  │  SQLAlchemy ORM + Pydantic│                      │
│  └────────────┬────────────┘                       │
└────────────────┼────────────────────────────────────┘
                 │
┌────────────────▼────────────────────────────────────┐
│               数据存储层                              │
│                                                      │
│  ┌──────────────┐    ┌─────────────────┐           │
│  │  MySQL 8.0   │    │  本地文件系统    │           │
│  │  (结构化数据) │    │  (上传图片存储) │           │
│  └──────────────┘    └─────────────────┘           │
└─────────────────────────────────────────────────────┘
```

---

## 技术栈详解

### 前端技术栈

| 技术 | 版本 | 说明 |
|------|------|------|
| **Vue 3** | ^3.4.15 | 渐进式 JavaScript 框架，组合式 API (Composition API) |
| **TypeScript** | ^5.3.3 | 类型安全的前端开发语言 |
| **Vite** | ^5.0.11 | 新一代前端构建工具，开发体验极佳 |
| **Vue Router** | ^4.2.5 | Vue 官方路由管理，守卫机制实现权限控制 |
| **Pinia** | ^2.1.7 | Vue 3 官方推荐的状态管理库 |
| **Element Plus** | ^2.5.3 | 基于 Vue 3 的组件库，提供丰富 UI 组件 |
| **ECharts** | ^5.5.0 | 百度开源的数据可视化图表库 |
| **vue-echarts** | ^6.6.8 | ECharts 的 Vue 3 封装组件 |
| **Axios** | ^1.6.5 | HTTP 请求库，前端与后端通信 |
| **Tailwind CSS** | ^3.4.1 | 原子化 CSS 框架（配置已引入） |

### 后端技术栈

| 技术 | 版本 | 说明 |
|------|------|------|
| **FastAPI** | 0.109.0 | 现代、高性能 Python Web 框架，基于 Starlette |
| **Python** | 3.10+ | 主要开发语言 |
| **Uvicorn** | 0.27.0 | ASGI 服务器，用于运行 FastAPI 应用 |
| **SQLAlchemy** | 2.0.25 | Python ORM 框架，支持多种数据库 |
| **PyMySQL** | 1.1.0 | MySQL 数据库驱动 |
| **Pydantic** | 2.5.3 | 数据验证库，用于请求/响应数据模型定义 |
| **PyJWT** | 2.8.0 | JSON Web Token 认证 |
| **Passlib + Bcrypt** | 1.7.4 | 密码哈希与安全存储 |
| **Python-multipart** | 0.0.6 | FastAPI 文件上传支持 |
| **Pillow** | 10.2.0 | Python 图像处理库 |
| **OpenCV** | 4.9.0 | 计算机视觉库（图像预处理） |
| **PyTorch** | 2.2.0 | 深度学习框架（AI 模型推理） |

---

## 项目结构

```
crop-disease-system/
├── backend/                        # 后端项目
│   ├── app/
│   │   ├── api/                   # API 路由层（每个功能模块一个文件）
│   │   │   ├── __init__.py        # 路由汇总导出
│   │   │   ├── auth.py            # 认证模块（登录/注册）
│   │   │   ├── user.py            # 用户管理
│   │   │   ├── detect.py          # 病虫害识别
│   │   │   ├── record.py          # 识别记录
│   │   │   ├── disease.py         # 病害知识库
│   │   │   ├── statistics.py      # 统计分析
│   │   │   ├── feedback.py        # 反馈纠错
│   │   │   ├── alert.py           # 病虫害预警
│   │   │   ├── pesticide.py       # 用药推荐
│   │   │   ├── yield_record.py    # 产量记录
│   │   │   ├── farm_calendar.py   # 农事日历
│   │   │   ├── field.py           # 地块管理
│   │   │   ├── notification.py    # 消息通知
│   │   │   ├── favorite.py        # 我的收藏
│   │   │   └── operation_log.py   # 操作日志
│   │   ├── core/                  # 核心配置
│   │   │   ├── config.py          # 应用配置（环境变量管理）
│   │   │   ├── database.py        # 数据库连接配置
│   │   │   └── security.py        # JWT / 密码安全工具
│   │   ├── models/                # SQLAlchemy 数据模型
│   │   │   ├── user.py            # 用户模型
│   │   │   ├── record.py          # 识别记录模型
│   │   │   ├── disease.py         # 病害知识模型
│   │   │   ├── alert.py           # 预警模型
│   │   │   ├── pesticide.py       # 农药模型
│   │   │   ├── yield_record.py    # 产量记录模型
│   │   │   ├── field.py           # 地块模型
│   │   │   ├── farm_calendar.py   # 农事日历模型
│   │   │   ├── notification.py    # 消息通知模型
│   │   │   ├── favorite.py        # 收藏模型
│   │   │   ├── feedback.py        # 反馈模型
│   │   │   └── operation_log.py   # 操作日志模型
│   │   ├── schemas/               # Pydantic 数据模型（请求/响应）
│   │   │   ├── user.py
│   │   │   ├── record.py
│   │   │   ├── disease.py
│   │   │   └── feedback.py
│   │   ├── services/              # 业务逻辑层（预留）
│   │   ├── utils/                  # 工具函数（预留）
│   │   └── main.py                # FastAPI 应用入口
│   ├── uploads/                    # 上传文件存储目录（自动创建）
│   ├── requirements.txt            # Python 依赖
│   ├── .env                        # 环境变量配置
│   ├── run.py                      # 启动脚本
│   └── seed.py                     # 数据初始化脚本
│
├── frontend/                       # 前端项目
│   ├── src/
│   │   ├── api/                    # Axios API 请求封装
│   │   │   ├── alert.ts
│   │   │   ├── favorite.ts
│   │   │   ├── field.ts
│   │   │   ├── notification.ts
│   │   │   ├── pesticide.ts
│   │   │   ├── statistics.ts
│   │   │   ├── user.ts
│   │   │   └── yield.ts
│   │   ├── assets/                 # 静态资源
│   │   ├── components/             # 公共组件
│   │   │   └── Layout.vue          # 主布局组件（侧边栏+顶部栏）
│   │   ├── router/
│   │   │   └── index.ts           # 路由配置 + 权限守卫
│   │   ├── stores/
│   │   │   └── user.ts            # Pinia 用户状态管理
│   │   ├── views/                  # 页面视图
│   │   │   ├── Login.vue          # 登录页
│   │   │   ├── Register.vue       # 注册页
│   │   │   ├── Dashboard.vue      # 首页仪表盘
│   │   │   ├── DiseaseDetect.vue  # 病虫害识别
│   │   │   ├── HistoryRecord.vue  # 历史记录
│   │   │   ├── DiseaseKnowledge.vue # 病害知识库
│   │   │   ├── DataAnalysis.vue   # 数据分析
│   │   │   ├── Alerts.vue         # 病虫害预警
│   │   │   ├── Pesticides.vue     # 用药推荐
│   │   │   ├── Yields.vue         # 产量记录
│   │   │   ├── Calendar.vue       # 农事日历
│   │   │   ├── Fields.vue         # 地块管理
│   │   │   ├── Notifications.vue   # 消息通知
│   │   │   ├── Favorites.vue      # 我的收藏
│   │   │   ├── Feedback.vue       # 反馈纠错
│   │   │   ├── Logs.vue           # 操作日志
│   │   │   ├── UserManage.vue     # 用户管理
│   │   │   └── UserCenter.vue     # 个人中心
│   │   ├── App.vue                # 根组件
│   │   └── main.ts                # 前端入口文件
│   ├── public/
│   ├── index.html
│   ├── package.json               # 前端依赖
│   ├── vite.config.ts             # Vite 配置
│   ├── tsconfig.json              # TypeScript 配置
│   └── dist/                      # 生产构建输出目录
│
└── README.md                      # 项目文档
```

---

## 数据库设计

系统采用 **MySQL 8.0** 数据库，使用 SQLAlchemy ORM 进行数据建模，所有表均通过 `id` 主键 + `create_time` 创建时间统一管理。

### 数据表概览

| 表名 | 说明 | 主要字段 |
|------|------|---------|
| `users` | 用户表 | username, password_hash, phone, role, status |
| `detect_records` | 识别记录表 | user_id, image_url, crop_name, disease_name, confidence, severity, suggestion |
| `diseases` | 病害知识表 | crop_name, disease_name, disease_type, symptom, cause, prevention, image_url |
| `alerts` | 病虫害预警表 | user_id, crop_name, disease_name, risk_level, description, is_read |
| `pesticides` | 农药推荐表 | disease_name, pesticide_name, pesticide_type, usage, precautions, safety_interval |
| `yield_records` | 产量记录表 | user_id, crop_name, field_name, area, expected_yield, actual_yield, yield_unit |
| `fields` | 地块管理表 | user_id, field_name, area, location, crop_name, soil_type |
| `farm_calendars` | 农事日历表 | user_id, title, content, event_date, event_type, is_completed |
| `notifications` | 消息通知表 | user_id, title, content, type, is_read |
| `favorites` | 收藏表 | user_id, target_type, target_id, remark |
| `feedbacks` | 反馈纠错表 | user_id, record_id, content, status |
| `operation_logs` | 操作日志表 | user_id, action, target, detail, ip_address |

### 用户角色权限

| 角色 | 说明 | 权限范围 |
|------|------|---------|
| `admin` | 管理员 | 所有功能 + 用户管理 + 操作日志 |
| `user` | 普通用户 | 个人数据操作、识别、知识库等业务功能 |

---

## AI 识别模块

### 病害类别覆盖

系统支持识别以下 **10 种作物** 的病虫害，共计 **53 个类别**：

| 作物 | 病害数量 | 类别示例 |
|------|---------|---------|
| 番茄 | 7 | 早疫病、晚疫病、叶霉病、灰霉病、病毒病、青枯病、斑枯病 |
| 黄瓜 | 6 | 霜霉病、白粉病、灰霉病、角斑病、枯萎病、病毒病 |
| 水稻 | 5 | 稻瘟病、纹枯病、白叶枯病、条纹叶枯病、恶苗病 |
| 小麦 | 5 | 锈病、白粉病、赤霉病、纹枯病、蚜虫 |
| 玉米 | 5 | 大斑病、小斑病、锈病、螟虫、粗缩病 |
| 苹果 | 5 | 腐烂病、轮纹病、斑点落叶病、花叶病、蚜虫 |
| 葡萄 | 5 | 霜霉病、白粉病、灰霉病、黑痘病、炭疽病 |
| 棉花 | 5 | 枯萎病、黄萎病、立枯病、锈病、蚜虫 |
| 柑橘 | 5 | 溃疡病、黄龙病、炭疽病、疮痂病、红蜘蛛 |
| 大豆 | 4 | 花叶病、锈病、褐斑病、蚜虫 |

### 识别流程

```
用户上传图片 (JPG/PNG/WebP)
       │
       ▼
图片格式校验 (仅支持 jpeg/png/webp)
       │
       ▼
保存到 uploads/detections/ 目录
       │
       ▼
调用 DiseaseClassifier 分类器
       │
       ├─► 真实模型推理（预留，待 model.pth 就位后启用）
       │
       └─► 合成预测（当前默认）
            ├─ 提取图像颜色统计特征
            ├─ 生成 MD5 哈希作为随机种子（确保同一图片结果一致）
            ├─ 绿色比例高 → 健康结果
            └─ 否则 → 基于颜色方差确定严重程度
       │
       ▼
返回识别结果 + 防治建议
       │
       ▼
保存 DetectRecord 到数据库
```

### 模型预留接口

当真实 PyTorch 模型文件 (`model.pth`) 准备就绪后，只需在 `detect.py` 的 `DiseaseClassifier._real_predict()` 方法中实现推理逻辑，合成预测会自动降级为兜底方案，无需修改 API 接口。

---

## 部署指南

### 环境要求

| 环境 | 要求 |
|------|------|
| Python | 3.10 或更高 |
| Node.js | 16.x 或更高 |
| MySQL | 8.0 或更高 |
| 操作系统 | Windows / Linux / macOS |

### 1. 数据库初始化

```sql
-- 创建数据库
CREATE DATABASE crop_disease_db
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

-- 创建用户（可选）
CREATE USER 'cropuser'@'localhost' IDENTIFIED BY 'your_password';
GRANT ALL PRIVILEGES ON crop_disease_db.* TO 'cropuser'@'localhost';
FLUSH PRIVILEGES;
```

### 2. 后端部署

```bash
# 进入后端目录
cd backend

# 安装依赖
pip install -r requirements.txt

# 配置环境变量（修改 .env 文件）
# DATABASE_URL=mysql+pymysql://root:password@localhost:3306/crop_disease_db
# SECRET_KEY=your-secret-key-change-this-in-production

# 启动服务
uvicorn app.main:app --host 0.0.0.0 --port 8081 --reload
```

> 服务启动后自动创建所有数据库表（SQLAlchemy `create_all`）

### 3. 前端部署

```bash
# 进入前端目录
cd frontend

# 安装依赖
npm install

# 开发模式
npm run dev      # 访问 http://localhost:3000

# 生产构建
npm run build    # 输出到 dist/ 目录
```

### 4. 初始管理员账号

运行 `seed.py` 或通过注册接口创建用户后，在数据库中将 `users` 表的 `role` 字段手动改为 `admin`。

---

## 开发指南

### 前端开发

```bash
cd frontend
npm install
npm run dev     # 热重载开发，API 请求代理到 :8081
```

**添加新页面步骤：**
1. 在 `src/views/` 下创建 `.vue` 文件
2. 在 `src/router/index.ts` 的 `children` 中添加路由
3. 在 `Layout.vue` 的 `navGroups` 中添加导航菜单项

### 后端开发

**添加新 API 模块步骤：**
1. 在 `app/models/` 创建数据模型
2. 在 `app/schemas/` 创建 Pydantic 模型
3. 在 `app/api/` 创建路由文件
4. 在 `app/main.py` 的 `include_router` 中注册路由

### API 请求流程（前端 → 后端）

```
前端 Axios
    │
    ▼
vite.config.ts 代理（开发环境）
  /api/* → http://127.0.0.1:8081/api/*
  /uploads/* → http://127.0.0.1:8081/uploads/*
    │
    ▼
后端 FastAPI 路由
    │
    ▼
JWT Token 验证（get_current_user 依赖）
    │
    ▼
业务逻辑 + 数据库操作
    │
    ▼
Pydantic 响应模型序列化
    │
    ▼
返回 JSON 给前端
```

---

## API 接口文档

> Base URL: `http://localhost:8081`（开发环境）

### 认证模块 `/api/auth`

| 方法 | 路径 | 说明 | 认证 |
|------|------|------|------|
| POST | `/api/auth/register` | 用户注册 | 否 |
| POST | `/api/auth/login` | 用户登录（返回 JWT Token） | 否 |

### 核心业务 `/api/`

| 前缀 | 模块 | 主要接口 |
|------|------|---------|
| `/api/detect` | 病虫害识别 | POST `/upload` 图片上传识别 |
| `/api/record` | 识别记录 | GET `/list` 分页列表、DELETE `/{id}` 删除 |
| `/api/disease` | 病害知识 | GET `/list` 列表、GET `/{id}` 详情、GET `/crops` 作物列表 |
| `/api/statistics` | 统计分析 | GET `/dashboard` 仪表盘数据 |
| `/api/feedback` | 反馈纠错 | POST `/create` 提交反馈 |
| `/api/alert` | 病虫害预警 | GET `/list` 列表、PUT `/{id}/read` 标记已读 |
| `/api/pesticide` | 用药推荐 | GET `/list` 列表、GET `/by-disease/{name}` 按病害查询 |
| `/api/yield` | 产量记录 | GET `/list`、POST `/create`、DELETE `/{id}`、POST `/generate` 示例数据 |
| `/api/calendar` | 农事日历 | GET `/list`、POST `/create`、PUT `/{id}`、DELETE `/{id}` |
| `/api/field` | 地块管理 | GET `/list`、POST `/create`、PUT `/{id}`、DELETE `/{id}` |
| `/api/notification` | 消息通知 | GET `/list`、PUT `/{id}/read` |
| `/api/favorite` | 收藏 | GET `/list`、POST `/create`、DELETE `/{id}` |
| `/api/user` | 用户管理 | GET `/info`、PUT `/update-info`、PUT `/change-password` |
| `/api/logs` | 操作日志 | GET `/list`（仅管理员） |
| `/api/users` | 用户管理 | GET `/list`、PUT `/{id}/status`（仅管理员） |

### 认证方式

除登录/注册外，所有接口均需在请求头中携带 JWT Token：

```
Authorization: Bearer <access_token>
```

---

## 未来扩展方向

- [ ] 接入真实训练好的 PyTorch 模型（`model.pth`）替代合成预测
- [ ] 接入天气 API，根据温湿度数据自动生成病虫害预警
- [ ] 支持移动端 APP（Flutter / React Native）
- [ ] 添加 WebSocket 实时推送预警通知
- [ ] 集成 Redis 缓存提升查询性能
- [ ] 部署文档（Docker / Nginx 配置）
- [ ] CI/CD 自动化构建与部署
