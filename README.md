# 景区业态管理系统

## 项目简介

景区业态管理系统是一个基于 Python/Flask 框架开发的综合性景区运营管理平台，涵盖园内商户管理、游乐设备排班、票务统计、节庆活动落地和游客投诉归档五大核心功能模块，帮助景区实现数字化、精细化管理。

## 技术栈

- **后端框架**: Flask 3.0
- **ORM**: Flask-SQLAlchemy 3.1
- **数据库**: SQLite
- **认证**: Flask-Login 0.6
- **模板引擎**: Jinja2
- **前端**: 原生 HTML/CSS/JavaScript
- **容器化**: Docker

## 功能模块

### 1. 园内商户管理
- 商户信息增删改查
- 按类别（餐饮/零售/娱乐/服务）筛选
- 按状态（运营中/已停业/装修中）筛选
- 关键词搜索
- 合同起止日期和月租金管理

### 2. 游乐设备排班
- 设备信息管理（类型/容量/状态/日检状态）
- 排班计划创建与管理
- 排班状态流转（待执行→执行中→已完成）
- 按日期筛选排班
- 设备维护记录

### 3. 票务统计
- 票务记录管理（成人票/儿童票/老人票/团体票/年卡）
- 按票种、渠道、日期维度统计
- 每日收入趋势分析
- 渠道销售对比
- 支持平日/周末/节假日分类

### 4. 节庆活动落地
- 活动创建与编辑
- 活动状态管理（筹备中/进行中/已结束）
- 预算与实际花费对比
- 按类型（节庆/文化/演艺/促销）筛选
- 负责人指派

### 5. 游客投诉归档
- 投诉登记与分类（服务态度/设施问题/环境卫生/安全隐患/价格争议/其他）
- 投诉处理流程（待处理→处理中→已处理）
- 处理人指派与处理结果记录
- 按类型和状态筛选

### 6. 管理仪表盘
- 关键指标概览（商户数/设备数/售票量/收入/投诉数）
- 商户状态分布
- 活动状态分布
- 投诉状态与类型分布
- 今日排班一览
- 近7天收入趋势
- 渠道销售统计

### 7. 用户认证
- 用户注册与登录
- Flask-Login 会话管理
- 角色区分（admin/staff）

## 目录结构

```
repo/
├── app/
│   ├── __init__.py          # Flask 应用工厂
│   ├── models/              # 数据模型层
│   │   ├── user.py          # 用户模型
│   │   ├── merchant.py      # 商户模型
│   │   ├── equipment.py     # 设备与排班模型
│   │   ├── ticket.py        # 票务模型
│   │   ├── event.py         # 活动模型
│   │   └── complaint.py     # 投诉模型
│   ├── routes/              # 路由控制器层
│   │   ├── main.py          # 主页与仪表盘路由
│   │   ├── auth.py          # 认证路由
│   │   ├── merchants.py     # 商户路由
│   │   ├── equipment.py     # 设备与排班路由
│   │   ├── tickets.py       # 票务路由
│   │   ├── events.py        # 活动路由
│   │   └── complaints.py    # 投诉路由
│   ├── services/            # 业务逻辑服务层
│   │   ├── user_service.py
│   │   ├── merchant_service.py
│   │   ├── equipment_service.py
│   │   ├── ticket_service.py
│   │   ├── event_service.py
│   │   └── complaint_service.py
│   ├── templates/           # Jinja2 模板
│   │   ├── base.html
│   │   ├── index.html
│   │   ├── partials/        # 公共组件
│   │   ├── auth/            # 登录注册页面
│   │   ├── merchants/       # 商户管理页面
│   │   ├── equipment/       # 设备与排班页面
│   │   ├── tickets/         # 票务管理页面
│   │   ├── events/          # 活动管理页面
│   │   ├── complaints/      # 投诉管理页面
│   │   └── dashboard/       # 仪表盘页面
│   └── static/              # 静态资源
│       ├── css/style.css
│       └── js/main.js
├── config.py                # 应用配置
├── app.py                   # 应用入口
├── seed.py                  # 种子数据脚本
├── requirements.txt         # Python 依赖
└── .gitignore
```

## 快速开始

### 本地运行

```bash
cd repo
pip install -r requirements.txt
python seed.py
python app.py
```

访问 http://localhost:5000 即可使用系统。

### 默认账号

| 角色 | 用户名 | 密码 |
|------|--------|------|
| 管理员 | admin | admin123 |
| 普通员工 | zhangwei | 123456 |
| 普通员工 | lina | 123456 |
| 普通员工 | wangfang | 123456 |

### Docker 部署

```bash
cd scenic-manage
docker build -t scenic-manage .
docker run -d -p 5000:5000 scenic-manage
```

如需启用 SSH 插件：

```bash
docker run -d \
  -p 5000:5000 \
  -p 2222:22 \
  -e SSH_ENABLE=true \
  -e SSH_USER=dev \
  -e SSH_PASSWORD=dev123 \
  scenic-manage
```

## 架构说明

系统采用 MVC 架构设计：

- **Model 层**（`app/models/`）：定义 SQLAlchemy 数据模型，映射数据库表结构
- **Service 层**（`app/services/`）：封装业务逻辑，提供数据操作接口
- **Route 层**（`app/routes/`）：处理 HTTP 请求，调用 Service 层，返回视图
- **Template 层**（`app/templates/`）：Jinja2 模板，渲染前端页面

数据流向：Request → Route → Service → Model → Database

## 种子数据

系统内置了丰富的中文种子数据：

- 4 个用户账号
- 13 个商户（含餐饮、零售、娱乐、服务类别）
- 8 台游乐设备
- 56 条排班记录（8台设备 × 7天）
- 150 条票务记录（5种票种 × 30天）
- 7 个节庆活动
- 10 条投诉记录

## 许可证

MIT License
