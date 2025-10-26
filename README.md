# AWTRIX 3 控制系统

一个完整的 AWTRIX 3 设备控制解决方案，提供网页控制面板和 MQTT 消息推送系统。

## 项目组成

- 🌐 **网页控制面板** - 浏览器直连设备，适合局域网使用
- 🔔 **MQTT 推送系统** - Docker 部署，支持远程消息推送和 API 调用

---

## 一、网页控制面板

### 功能特性

#### 🎨 自定义文字显示
- 发送自定义文字到设备
- 支持颜色选择（色板 + 十六进制）
- 可选图标显示（LaMetric 图标库）
- 循环滚动控制
- 持久显示模式
- 自定义显示时长

#### ⚡ 快速预设
一键应用常用配置：
- **简洁时间** - 仅显示时间和日期
- **完整信息** - 显示所有系统信息（时间、日期、温度、湿度、电池）
- **大号时钟** - 大字体时钟模式
- **多彩显示** - 多种颜色的组合显示

#### ⚙️ 自定义设置
- **亮度控制** - 滑块调节 0-255 级亮度
- **时间模式** - 7 种显示模式可选
  - 时间 + 底部星期条
  - 时间 + 日历 + 底部星期条
  - 时间 + 日历 + 顶部星期条
  - 时间 + 日历图标 + 底部星期条
  - 时间 + 日历图标 + 顶部星期条
  - 大号时钟
  - 二进制时钟
- **应用控制** - 开关各个内置应用（时间、日期、温度、湿度、电池）
- **时间设置** - 应用显示时长、滚动速度、自动切换
- **颜色设置** - 全局文字颜色、时间颜色、日期颜色
- **设备控制** - 远程重启设备

#### 📊 实时监控
- 查看当前设备设置
- 刷新获取最新状态
- 显示所有配置参数

## 使用方法

### 1. 打开网页
直接用浏览器打开 `awtrix_web_panel.html` 文件即可使用。

### 2. 配置设备地址
在页面顶部输入你的 AWTRIX 设备地址，例如：
```
http://192.168.1.4
```

地址会自动保存到浏览器本地存储，下次访问无需重新输入。

### 3. 开始使用
- 点击"刷新设置"按钮加载设备当前配置
- 修改各项设置后点击对应的"应用"按钮
- 在自定义文字区域输入内容并点击"发送显示"

### 网络要求

网页控制面板适合局域网使用，如需远程访问请使用下面的 MQTT 推送系统。

### 技术架构

- **纯前端实现** - 无需后端服务器
- **Vue.js 3** - 响应式界面框架
- **原生 Fetch API** - HTTP 请求
- **localStorage** - 本地配置存储
- **响应式设计** - 支持移动设备

---

## 二、MQTT 推送系统

### 系统简介

一个基于 Docker 的完整 MQTT 消息推送系统，提供 HTTP API 接口，支持从任何地方向 AWTRIX 设备发送消息。

### 核心组件

- **Mosquitto MQTT Broker** - 消息中间件
- **FastAPI 服务** - HTTP API 接口
- **Docker Compose** - 容器编排

### 主要功能

- 📡 **HTTP API** - RESTful 风格的 API 接口
- 🔐 **安全认证** - 支持 API Key 认证
- 🌍 **远程访问** - 可通过公网访问
- 📚 **自动文档** - Swagger UI 接口文档
- 🐳 **容器化** - Docker 一键部署

### 快速开始

```bash
# 1. 进入 mqtt 目录
cd mqtt

# 2. 配置环境变量
cp .env.template .env
# 编辑 .env 文件，设置你的配置

# 3. 启动服务
docker compose up -d

# 4. 查看日志
docker compose logs -f

# 5. 测试 API
curl http://localhost:8000/health
```

### API 示例

**发送通知：**
```bash
curl -X POST http://localhost:8000/notify \
  -H "Content-Type: application/json" \
  -d '{
    "text": "Hello AWTRIX!",
    "color": "#00FF00",
    "icon": 1234
  }'
```

**创建自定义应用：**
```bash
curl -X POST http://localhost:8000/custom/weather \
  -H "Content-Type: application/json" \
  -d '{
    "text": "25°C ☀️",
    "color": "#FFD700",
    "icon": 2283
  }'
```

### 详细文档

完整的部署和使用指南请查看：**[MQTT 部署文档](docs/MQTT_SETUP.md)**

包含内容：
- 详细部署步骤
- API 完整文档
- 故障排查指南
- 安全最佳实践
- 进阶功能（定时推送、智能家居集成）

---

## 常见问题

### 网页控制面板

**无法连接设备？**
1. 检查设备地址是否正确
2. 确保设备已开机并连接到网络
3. 尝试在浏览器中访问 `http://设备IP/api/stats` 测试连接

**设置无法生效？**
1. 点击"刷新设置"查看是否已应用
2. 某些设置需要重启设备后生效
3. 检查浏览器控制台是否有错误信息

### MQTT 推送系统

**MQTT 连接失败？**
- 检查 Docker 容器是否正常运行：`docker compose ps`
- 查看日志：`docker compose logs mosquitto`

**API 调用返回 401？**
- 检查是否正确设置了 `X-Api-Key` 请求头
- 确认 API Key 与 `.env` 文件中的配置一致

**AWTRIX 设备无法连接到 MQTT？**
- 确认设备和服务器网络可互通
- 检查 AWTRIX 的 MQTT 配置是否正确
- 验证防火墙是否开放 1883 端口

## 参考资料

- [AWTRIX 3 官方文档](https://github.com/blueforcer/awtrix3)
- [AWTRIX 3 API 文档](https://github.com/blueforcer/awtrix3/blob/main/docs/api.md)
- [LaMetric 图标库](https://developer.lametric.com/icons)
- [Mosquitto 文档](https://mosquitto.org/documentation/)
- [FastAPI 文档](https://fastapi.tiangolo.com/)

## 项目结构

```
AWTRIX3/
├── awtrix_web_panel.html       # 网页控制面板
├── config.json                 # 设备配置
├── config.json.template        # 配置模板
├── mqtt/                       # MQTT 推送系统
│   ├── docker-compose.yml      # Docker 编排配置
│   ├── .env.template           # 环境变量模板
│   ├── mosquitto/              # Mosquitto 配置
│   │   ├── config/
│   │   ├── data/
│   │   └── log/
│   └── api/                    # API 服务
│       ├── Dockerfile
│       ├── requirements.txt
│       ├── main.py
│       ├── mqtt_client.py
│       └── config.py
└── docs/
    └── MQTT_SETUP.md           # MQTT 部署文档
```

## 许可证

本项目基于 AWTRIX 3 官方 API 开发，遵循 MIT 许可证。

---

**选择适合你的方案：**
- 💻 仅需局域网控制 → 使用网页控制面板
- 🌍 需要远程访问控制 → 部署 MQTT 推送系统
- 🚀 两者都想要 → 可以同时使用！