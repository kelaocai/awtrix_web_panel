# MQTT 快速使用指南

## 启动服务

```bash
cd mqtt
cp .env.template .env
# 编辑 .env，设置 MQTT_USERNAME、MQTT_PASSWORD、AWTRIX_TOPIC_PREFIX
docker compose up -d
./setup-auth.sh
docker compose restart mosquitto awtrix-api
```

## 初始化设备（重要！）

**必须执行此步骤，否则时钟不会显示！**

```bash
python3 init_awtrix.py
```

或手动执行：

```bash
curl -X POST http://localhost:8000/settings \
  -H "Content-Type: application/json" \
  -d '{"TIM":true,"DAT":true,"ATIME":7,"ATRANS":true}'
```

## 常用命令

### 发送通知

```bash
curl -X POST http://localhost:8000/notify \
  -H "Content-Type: application/json" \
  -d '{
    "text": "Hello!",
    "color": "#00FF00",
    "icon": 1234
  }'
```

### 创建自定义应用

```bash
curl -X POST http://localhost:8000/custom/weather \
  -H "Content-Type: application/json" \
  -d '{
    "text": "25°C",
    "color": "#FFD700",
    "icon": 2283
  }'
```

### 修改亮度

```bash
curl -X POST http://localhost:8000/settings \
  -H "Content-Type: application/json" \
  -d '{"BRI": 100}'
```

### 查看服务状态

```bash
# 健康检查
curl http://localhost:8000/health

# 查看日志
docker compose logs -f

# 查看容器状态
docker compose ps
```

## 故障排查

### 时钟不显示？

运行初始化脚本：
```bash
python3 init_awtrix.py
```

### API 无法连接？

检查服务状态：
```bash
docker compose ps
docker compose logs awtrix-api
```

### MQTT 连接失败？

检查 AWTRIX 设备配置：
- MQTT Broker IP: 你的服务器 IP
- MQTT Port: 1883
- MQTT Prefix: awtrix

## 更多信息

详细文档：`../docs/MQTT_SETUP.md`

API 文档：http://localhost:8000/docs
