# AWTRIX MQTT 服务器部署指南

本指南将帮助你部署一个完整的 MQTT 消息推送系统，实现远程控制 AWTRIX 设备。

## 系统架构

```
┌─────────────────┐      HTTP API       ┌──────────────┐
│  客户端应用      │ ─────────────────> │  API 服务     │
│ (手机/网页/脚本) │                     │  (FastAPI)   │
└─────────────────┘                     └──────┬───────┘
                                               │ MQTT
                                               ▼
                                        ┌──────────────┐
                                        │   Mosquitto  │
                                        │     Broker   │
                                        └──────┬───────┘
                                               │ MQTT
                                               ▼
                                        ┌──────────────┐
                                        │   AWTRIX 3   │
                                        │    设备      │
                                        └──────────────┘
```

## 功能特性

- ✅ **MQTT Broker**: Eclipse Mosquitto 2.0
- ✅ **HTTP API**: FastAPI + Python
- ✅ **容器化部署**: Docker Compose
- ✅ **远程控制**: 通过 API 向 AWTRIX 推送消息
- ✅ **完整文档**: API 自动生成文档（Swagger UI）
- ✅ **安全认证**: 支持 API Key 认证

## 前提条件

### 系统要求
- 操作系统: Linux / macOS / Windows (WSL2)
- Docker 版本: 20.10+
- Docker Compose 版本: 2.0+
- 内存: 至少 512MB 可用内存
- 存储: 至少 1GB 可用空间

### 检查 Docker 环境
```bash
# 检查 Docker 版本
docker --version

# 检查 Docker Compose 版本
docker compose version

# 测试 Docker 是否正常运行
docker run hello-world
```

## 快速开始

### 1. 准备配置文件

进入 mqtt 目录并创建环境变量配置：

```bash
cd mqtt
cp .env.template .env
```

编辑 `.env` 文件，配置你的参数：

```bash
# 示例配置
MQTT_USERNAME=awtrix
MQTT_PASSWORD=replace-with-a-strong-password
AWTRIX_TOPIC_PREFIX=awtrix    # 你的 AWTRIX 设备的 MQTT 前缀
API_KEY=your_secret_key       # API 密钥（可选，建议设置）
```

### 2. 启动服务

```bash
# 启动所有服务（后台运行）
docker compose up -d

# 根据 .env 创建 Mosquitto 密码文件
./setup-auth.sh

# 重启服务以加载认证信息
docker compose restart mosquitto awtrix-api

# 查看日志
docker compose logs -f

# 查看特定服务的日志
docker compose logs -f awtrix-api
docker compose logs -f mosquitto
```

### 3. 验证服务状态

**检查容器运行状态：**
```bash
docker compose ps
```

预期输出：
```
NAME                IMAGE                    STATUS
awtrix-api          mqtt-awtrix-api          Up
awtrix-mosquitto    eclipse-mosquitto:2.0    Up
```

**测试 API 服务：**
```bash
curl http://localhost:8000/health
```

预期响应：
```json
{
  "success": true,
  "message": "MQTT 已连接",
  "data": {
    "mqtt_connected": true
  }
}
```

### 4. 配置 AWTRIX 设备

在 AWTRIX 设备的配置界面中，设置 MQTT 参数：

1. 访问 AWTRIX 设备的 Web 界面（通常是 `http://设备IP`）
2. 进入 **Settings** → **MQTT**
3. 配置以下参数：

   ```
   MQTT Broker IP: <你的服务器 IP>
   MQTT Broker Port: 1883
   MQTT Username: (留空，如果未启用认证)
   MQTT Password: (留空，如果未启用认证)
   MQTT Prefix: awtrix
   ```

4. 点击 **Save** 并重启设备

### 5. 初始化 AWTRIX 设备

**重要：** 连接 MQTT 后，需要重新启用时钟应用，否则设备会一直等待 MQTT 消息。

运行初始化脚本：

```bash
# 安装依赖（如果需要）
pip3 install requests

# 运行初始化脚本
python3 init_awtrix.py
```

或者手动配置：

```bash
curl -X POST http://localhost:8000/settings \
  -H "Content-Type: application/json" \
  -d '{
    "TIM": true,
    "DAT": true,
    "ATIME": 7,
    "ATRANS": true
  }'
```

**说明：**
- `TIM: true` - 启用时间应用
- `DAT: true` - 启用日期应用
- `ATIME: 7` - 每个应用显示 7 秒
- `ATRANS: true` - 启用自动切换

### 6. 测试消息推送

发送一条测试通知：

```bash
curl -X POST http://localhost:8000/notify \
  -H "Content-Type: application/json" \
  -d '{
    "text": "Hello AWTRIX!",
    "color": "#00FF00",
    "icon": 1234
  }'
```

如果一切正常，AWTRIX 设备应该显示你发送的消息，然后自动返回时钟界面！

## API 使用指南

### API 文档

服务启动后，访问以下地址查看完整的 API 文档：

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### 核心 API 端点

#### 1. 发送通知

**POST** `/notify`

```bash
curl -X POST http://localhost:8000/notify \
  -H "Content-Type: application/json" \
  -d '{
    "text": "温度提醒",
    "color": "#FF6347",
    "icon": 2422,
    "duration": 15
  }'
```

参数说明：
- `text`: 显示文字（必填）
- `color`: 文字颜色（可选，默认白色）
- `icon`: 图标 ID（可选）
- `duration`: 显示时长，秒（可选，默认 10）
- `repeat`: 重复次数（可选，-1 为无限循环）
- `hold`: 是否持续显示（可选，默认 false）

#### 2. 创建自定义应用

**POST** `/custom/{app_name}`

```bash
curl -X POST http://localhost:8000/custom/weather \
  -H "Content-Type: application/json" \
  -d '{
    "text": "25°C ☀️",
    "color": "#FFD700",
    "icon": 2283
  }'
```

#### 3. 删除自定义应用

**DELETE** `/custom/{app_name}`

```bash
curl -X DELETE http://localhost:8000/custom/weather
```

#### 4. 修改设备设置

**POST** `/settings`

```bash
curl -X POST http://localhost:8000/settings \
  -H "Content-Type: application/json" \
  -d '{
    "BRI": 100,
    "TIM": true,
    "DAT": true,
    "TMODE": 1
  }'
```

常用设置：
- `BRI`: 亮度 (0-255)
- `TIM`: 启用时间应用
- `DAT`: 启用日期应用
- `TMODE`: 时间模式 (0-6)
- `ATIME`: 应用显示时长（秒）

#### 5. 电源控制

**POST** `/power`

```bash
# 开启显示
curl -X POST http://localhost:8000/power \
  -H "Content-Type: application/json" \
  -d '{"power": true}'

# 关闭显示
curl -X POST http://localhost:8000/power \
  -H "Content-Type: application/json" \
  -d '{"power": false}'
```

#### 6. 清除通知

**POST** `/dismiss`

```bash
curl -X POST http://localhost:8000/dismiss
```

#### 7. 重启设备

**POST** `/reboot`

```bash
curl -X POST http://localhost:8000/reboot
```

### 使用 API Key 认证

如果在 `.env` 文件中设置了 `API_KEY`，则所有请求都需要添加认证头：

```bash
curl -X POST http://localhost:8000/notify \
  -H "Content-Type: application/json" \
  -H "X-Api-Key: your_secret_key" \
  -d '{
    "text": "受保护的消息",
    "color": "#FF0000"
  }'
```

## Python 客户端示例

创建一个简单的 Python 脚本来发送消息：

```python
import requests

API_URL = "http://localhost:8000"
API_KEY = "your_secret_key"  # 如果启用了认证

headers = {
    "Content-Type": "application/json",
    "X-Api-Key": API_KEY  # 如果不需要认证，可以删除这行
}

def send_notification(text, color="#FFFFFF", icon=None):
    """发送通知到 AWTRIX"""
    payload = {
        "text": text,
        "color": color,
    }
    if icon:
        payload["icon"] = icon

    response = requests.post(
        f"{API_URL}/notify",
        json=payload,
        headers=headers
    )
    return response.json()

# 使用示例
result = send_notification("Hello from Python!", "#00FF00", 1234)
print(result)
```

## 远程访问配置

### 内网穿透（推荐）

使用内网穿透工具将服务暴露到公网：

**使用 Cloudflare Tunnel:**
```bash
# 安装 cloudflared
# 参考: https://developers.cloudflare.com/cloudflare-one/connections/connect-apps/

# 创建隧道
cloudflared tunnel create awtrix-api

# 配置路由
cloudflared tunnel route dns awtrix-api api.yourdomain.com

# 运行隧道
cloudflared tunnel run awtrix-api
```

**使用 ngrok:**
```bash
# 安装 ngrok
# 参考: https://ngrok.com/

# 创建隧道
ngrok http 8000
```

### 云服务器部署

如果你有云服务器（如 AWS、阿里云、腾讯云），可以直接部署：

1. 在云服务器上安装 Docker 和 Docker Compose
2. 克隆此项目
3. 按照上述步骤启动服务
4. 在安全组中开放端口：
   - 8000 (API)
   - 1883 (MQTT)
5. 配置 AWTRIX 设备连接到云服务器的公网 IP

**安全建议：**
- ✅ 启用 API Key 认证
- ✅ 配置 HTTPS（使用 Nginx 反向代理 + Let's Encrypt）
- ✅ 限制 IP 访问（如果可能）
- ✅ 定期更新容器镜像

## 管理和维护

### 常用命令

```bash
# 查看服务状态
docker compose ps

# 查看日志
docker compose logs -f

# 重启服务
docker compose restart

# 停止服务
docker compose stop

# 启动服务
docker compose start

# 完全停止并删除容器
docker compose down

# 重新构建并启动
docker compose up -d --build

# 查看资源使用情况
docker stats
```

### 日志管理

日志文件位置：
- Mosquitto 日志: `mqtt/mosquitto/log/mosquitto.log`
- API 日志: 使用 `docker compose logs awtrix-api` 查看

清理日志：
```bash
# 清理 Mosquitto 日志
echo "" > mqtt/mosquitto/log/mosquitto.log

# 限制 Docker 日志大小（编辑 docker-compose.yml）
services:
  awtrix-api:
    logging:
      driver: "json-file"
      options:
        max-size: "10m"
        max-file: "3"
```

### 备份和恢复

**备份 MQTT 数据：**
```bash
tar -czf mqtt-backup-$(date +%Y%m%d).tar.gz mqtt/mosquitto/data
```

**恢复数据：**
```bash
tar -xzf mqtt-backup-20250101.tar.gz
docker compose restart mosquitto
```

## 故障排查

### MQTT 连接失败

**问题**: API 日志显示 "MQTT 未连接"

**解决方案**:
1. 检查 Mosquitto 容器是否运行：
   ```bash
   docker compose ps mosquitto
   ```

2. 查看 Mosquitto 日志：
   ```bash
   docker compose logs mosquitto
   ```

3. 验证网络连通性：
   ```bash
   docker exec awtrix-api ping mosquitto
   ```

### AWTRIX 设备无法连接

**问题**: 设备无法连接到 MQTT Broker

**解决方案**:
1. 确认设备和服务器在同一网络（或网络可互通）
2. 检查防火墙是否开放 1883 端口
3. 验证 AWTRIX 设备的 MQTT 配置是否正确
4. 使用 MQTT 客户端工具测试连接（如 MQTT.fx）

### AWTRIX 不显示时钟

**问题**: 连接 MQTT 后，AWTRIX 设备不再显示默认时钟，只在收到消息时才显示

**原因**:
连接 MQTT 后，AWTRIX 会等待 MQTT 控制，默认应用可能被禁用。

**解决方案**:

**方法 1: 使用初始化脚本（推荐）**
```bash
cd mqtt
python3 init_awtrix.py
```

**方法 2: 手动配置**
```bash
curl -X POST http://localhost:8000/settings \
  -H "Content-Type: application/json" \
  -d '{
    "TIM": true,
    "DAT": true,
    "ATIME": 7,
    "ATRANS": true
  }'
```

**方法 3: 在 AWTRIX Web 界面配置**
1. 访问 `http://设备IP`
2. Settings → Apps
3. 启用 Time App 和 Date App
4. 启用 Auto Transition

**验证**:
发送测试消息后，设备应该显示消息，然后自动返回时钟界面。

### API 调用失败

**问题**: API 返回 401 Unauthorized

**解决方案**:
- 检查是否正确设置了 `X-Api-Key` 请求头
- 确认 API Key 与 `.env` 文件中的配置一致

**问题**: API 返回 500 Internal Server Error

**解决方案**:
1. 查看 API 日志：
   ```bash
   docker compose logs awtrix-api
   ```
2. 确认 MQTT 连接正常
3. 验证请求参数格式是否正确

### 端口冲突

**问题**: 启动时提示端口已被占用

**解决方案**:
```bash
# 查看端口占用情况
lsof -i :8000
lsof -i :1883

# 修改 docker-compose.yml 中的端口映射
ports:
  - "8001:8000"  # 将 API 端口改为 8001
```

## 性能优化

### 限制资源使用

在 `docker-compose.yml` 中添加资源限制：

```yaml
services:
  awtrix-api:
    deploy:
      resources:
        limits:
          cpus: '0.5'
          memory: 256M
        reservations:
          cpus: '0.25'
          memory: 128M
```

### 启用持久化会话

修改 `mosquitto.conf`：

```conf
# 启用持久化客户端会话
persistent_client_expiration 1h
```

## 进阶功能

### 定时推送消息

使用 cron 定时发送消息：

```bash
# 编辑 crontab
crontab -e

# 每天早上 8 点发送天气提醒
0 8 * * * curl -X POST http://localhost:8000/notify -H "Content-Type: application/json" -d '{"text": "早安！今天是个好天气", "color": "#FFD700", "icon": 2283}'
```

### 集成到智能家居

**Home Assistant 示例:**

```yaml
# configuration.yaml
rest_command:
  awtrix_notify:
    url: http://localhost:8000/notify
    method: POST
    headers:
      Content-Type: application/json
      X-Api-Key: your_secret_key
    payload: '{"text": "{{ message }}", "color": "{{ color }}", "icon": {{ icon }}}'

# 使用自动化发送通知
automation:
  - alias: "门铃通知到 AWTRIX"
    trigger:
      platform: state
      entity_id: binary_sensor.doorbell
      to: 'on'
    action:
      service: rest_command.awtrix_notify
      data:
        message: "有人按门铃"
        color: "#FF0000"
        icon: 2345
```

## 安全最佳实践

1. ✅ **启用 API Key 认证**
2. ✅ **使用 HTTPS**（通过 Nginx 反向代理）
3. ✅ **限制网络访问**（防火墙规则）
4. ✅ **定期更新镜像**
5. ✅ **不要暴露敏感信息**（使用 .env 文件）
6. ✅ **监控日志**（检测异常访问）

## 相关资源

- [AWTRIX 3 官方文档](https://github.com/blueforcer/awtrix3)
- [Mosquitto 文档](https://mosquitto.org/documentation/)
- [FastAPI 文档](https://fastapi.tiangolo.com/)
- [Docker 文档](https://docs.docker.com/)
- [LaMetric 图标库](https://developer.lametric.com/icons)

## 许可证

本项目遵循 MIT 许可证。

---

**提示**: 如有问题，请查看日志文件或提交 Issue。
