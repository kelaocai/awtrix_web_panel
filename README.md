# AWTRIX 3 控制系统

一个完整的 AWTRIX 3 设备控制解决方案，提供网页控制面板和 MQTT 消息推送系统。

## 项目组成

- 来源于 B 站视频:https://www.bilibili.com/video/BV1qRf6YeEXm


- 🌐 **网页控制面板** - 双模式支持（HTTP 本地直连 / MQTT 远程控制）
- 🔔 **MQTT 推送系统** - Docker 部署，支持远程消息推送和 API 调用

---

## 一、网页控制面板

### 📂 文件位置

所有网页控制面板相关文件位于 **`web_panel/`** 目录：

```
web_panel/
├── awtrix_web_panel.html          # 标准版 - 本地网络使用
├── awtrix_web_panel_offline.html  # 离线增强版 - 远程/不稳定网络
└── README.md                       # 详细使用说明
```

### 🔌 双模式支持

#### HTTP 模式（本地直连）
- ✅ 适用于设备和电脑在同一局域网
- ✅ 可以读取设备当前设置
- ✅ 响应速度快
- 使用文件：`awtrix_web_panel.html`（推荐）

#### MQTT 模式（远程控制）
- ✅ 可以远程控制（无需在同一网络）
- ✅ 通过互联网访问
- ✅ 支持多设备控制 
- 使用文件：`awtrix_web_panel_offline.html`（推荐）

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

### 快速开始

#### 本地网络使用（推荐新手）

1. 用浏览器打开 `web_panel/awtrix_web_panel.html`
2. 在页面顶部输入设备地址，例如：`http://192.168.1.4`
3. 点击"刷新设置"加载设备配置
4. 开始使用各项功能

#### 远程访问使用

1. 用浏览器打开 `web_panel/awtrix_web_panel_offline.html`
2. 切换连接模式开关到"MQTT (远程控制)"
3. 填写 MQTT 服务器配置（需提前部署 MQTT 系统，见下文）
4. 点击"连接 MQTT"建立连接
5. 开始远程控制设备

### 📖 详细文档

更多使用说明请查看：**[web_panel/README.md](web_panel/README.md)**

包含内容：
- 两种文件版本的区别
- HTTP/MQTT 模式详细配置
- 所有功能的使用说明
- 常见问题解答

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

**无法加载网页（显示 Vue is not defined）？**
1. 使用 `awtrix_web_panel_offline.html` 版本（支持多 CDN 备用）
2. 检查网络连接
3. 刷新页面重试

**HTTP 模式无法连接设备？**
1. 检查设备地址是否正确
2. 确保设备已开机并连接到网络
3. 确认设备和电脑在同一局域网
4. 尝试在浏览器中访问 `http://设备IP/api/stats` 测试连接

**MQTT 模式连接失败？**
1. 确认 MQTT 服务器地址正确（使用 WebSocket 协议：ws:// 或 wss://）
2. 检查用户名和密码
3. 确认 MQTT 主题前缀与设备端配置一致
4. 查看浏览器控制台错误信息

**设置无法生效？**
1. 点击"刷新设置"查看是否已应用（仅 HTTP 模式）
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
├── web_panel/                      # 网页控制面板
│   ├── awtrix_web_panel.html       # 标准版
│   ├── awtrix_web_panel_offline.html  # 离线增强版
│   └── README.md                   # 详细使用说明
├── config.json                     # 设备配置
├── config.json.template            # 配置模板
├── mqtt/                           # MQTT 推送系统
│   ├── docker-compose.yml          # Docker 编排配置
│   ├── .env.template               # 环境变量模板
│   ├── mosquitto/                  # Mosquitto 配置
│   │   ├── config/
│   │   ├── data/
│   │   └── log/
│   └── api/                        # API 服务
│       ├── Dockerfile
│       ├── requirements.txt
│       ├── main.py
│       ├── mqtt_client.py
│       └── config.py
└── docs/
    └── MQTT_SETUP.md               # MQTT 部署文档
```

## 许可证

本项目基于 AWTRIX 3 官方 API 开发，遵循 MIT 许可证。

---

**选择适合你的方案：**
- 💻 仅需本地网络控制 → 使用网页控制面板（HTTP 模式）
- 🌍 需要远程访问控制 → 使用网页控制面板（MQTT 模式）+ 部署 MQTT 推送系统
- 🤖 需要 API 集成 → 部署 MQTT 推送系统
- 🚀 全功能使用 → 两者结合！