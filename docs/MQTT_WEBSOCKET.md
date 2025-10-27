# AWTRIX 3 网页控制面板 - MQTT 版本说明

## 重要提示

由于浏览器安全限制，网页无法直接使用 TCP 连接 MQTT Broker（1883端口），必须通过 WebSocket 协议连接。

## 前提条件

### 1. Mosquitto 必须启用 WebSocket 支持

编辑 `mqtt/mosquitto/config/mosquitto.conf`，取消注释以下行：

```conf
# WebSocket 支持（浏览器客户端必需）
listener 9001
protocol websockets
```

### 2. 配置用户认证（如果启用了认证）

如果你的 Mosquitto 设置了 `allow_anonymous false`，需要创建用户：

```bash
# 进入 mosquitto 容器
docker exec -it awtrix-mosquitto sh

# 创建用户（会提示输入密码）
mosquitto_passwd -c /mosquitto/config/passwd awtrix_user

# 退出容器
exit

# 重启 Mosquitto 使配置生效
docker compose restart mosquitto
```

### 3. 开放防火墙端口

如果使用云服务器，需要在安全组中开放以下端口：
- 1883 (MQTT)
- 9001 (MQTT over WebSocket)

## 使用建议

由于浏览器 WebSocket 连接的局限性，建议：

1. **本地网络使用 HTTP 模式**
   - 直接连接设备 HTTP API
   - 速度快，延迟低
   - 不需要额外配置

2. **远程访问使用 MQTT 模式**
   - 通过公网 MQTT Broker
   - 需要配置 WebSocket
   - 适合移动设备访问

## 替代方案

如果 WebSocket 配置复杂，可以考虑：

1. **使用 API 网关**
   - 部署我们提供的 FastAPI 服务
   - 网页通过 HTTP API 调用
   - API 服务通过 MQTT 与设备通信

2. **VPN 连接**
   - 使用 VPN 连接到家庭网络
   - 网页使用 HTTP 模式直接访问设备

## 下一步

我将创建一个支持双模式（HTTP + MQTT）的网页版本，但请先确认：

1. 是否已启用 Mosquitto 的 WebSocket 支持？
2. MQTT 用户名和密码是什么？
3. 是否希望我同时创建简化版（只支持 HTTP）和完整版（HTTP + MQTT）？

请告知你的选择，我会相应调整实现方案。
