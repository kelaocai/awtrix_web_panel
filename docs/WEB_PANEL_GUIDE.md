# AWTRIX 网页控制面板 - 双模式使用指南

## 功能说明

网页控制面板现在支持两种连接模式：

- **HTTP 模式** - 直连设备，适合局域网使用
- **MQTT 模式** - 通过 MQTT Broker，适合远程访问

## 前提条件

### HTTP 模式
- 设备和电脑在同一局域网
- 知道 AWTRIX 设备的 IP 地址

### MQTT 模式
- Mosquitto MQTT Broker 已部署并运行
- **必须启用 WebSocket 支持**（端口 9001）
- 如果启用了认证，需要知道用户名和密码

## 启用 Mosquitto WebSocket

### 1. 修改 Mosquitto 配置

编辑 `mqtt/mosquitto/config/mosquitto.conf`：

```conf
# MQTT 协议监听端口（默认 1883）
listener 1883
protocol mqtt

# WebSocket 支持（浏览器客户端必需）
listener 9001
protocol websockets

# 允许匿名连接（生产环境建议设为 false）
allow_anonymous false

# 密码文件（启用用户名密码认证）
password_file /mosquitto/config/passwd
```

### 2. 创建 MQTT 用户

```bash
# 进入 mosquitto 容器
docker exec -it awtrix-mosquitto sh

# 创建用户（会提示输入密码两次）
mosquitto_passwd -c /mosquitto/config/passwd awtrix_user

# 如果文件已存在，添加新用户（不使用 -c 参数）
mosquitto_passwd /mosquitto/config/passwd another_user

# 退出容器
exit

# 重启 Mosquitto 使配置生效
cd mqtt
docker compose restart mosquitto
```

### 3. 验证 WebSocket 连接

使用在线 MQTT 客户端工具测试：
- 访问：https://www.hivemq.com/demos/websocket-client/
- Host: `your-server.example.com`
- Port: `9001`
- Path: `/`（保持默认）
- Username/Password: 你创建的用户

如果连接成功，说明 WebSocket 已正常工作。

### 4. 开放防火墙端口

在云服务器安全组中开放：
- **1883** - MQTT 端口（用于设备连接）
- **9001** - MQTT over WebSocket（用于网页连接）

## 使用方法

### HTTP 模式（本地直连）

1. 打开网页 `awtrix_web_panel_offline.html`
2. 确保连接模式开关处于 **关闭** 状态（显示"HTTP (本地直连)"）
3. 输入 AWTRIX 设备地址，例如：`http://192.168.1.4`
4. 点击"刷新设置"加载当前配置
5. 开始使用各项功能

**优点：**
- ✅ 速度快，延迟低
- ✅ 可以读取设备当前设置
- ✅ 无需额外配置

**限制：**
- ❌ 只能在局域网内使用
- ❌ 无法远程访问

### MQTT 模式（远程控制）

1. 打开网页 `awtrix_web_panel_offline.html`
2. 打开连接模式开关（显示"MQTT (远程控制)"）
3. 配置 MQTT 服务器信息：
   - **MQTT 服务器地址**：`ws://your-server.example.com:9001`
     - 注意：必须以 `ws://` 开头
     - 如果使用 SSL，则是 `wss://`
   - **MQTT 用户名**：你创建的用户名（如 `awtrix_user`）
   - **MQTT 密码**：对应的密码
   - **MQTT 主题前缀**：`awtrix`（与设备配置一致）
4. 点击"连接 MQTT"按钮
5. 等待连接成功（状态显示绿色圆点）
6. 开始使用各项功能

**优点：**
- ✅ 可以从任何地方访问
- ✅ 支持多设备同时控制
- ✅ 通过公网访问

**限制：**
- ❌ 无法读取设备当前设置
- ❌ 需要配置 MQTT Broker
- ❌ 依赖网络质量

## 连接状态指示

### 连接状态圆点
- 🟢 **绿色** - 已连接
- 🟡 **黄色** - 连接中
- 🔴 **红色** - 未连接

### 状态信息栏
网页顶部会显示操作结果：
- **绿色** - 成功
- **红色** - 错误
- **蓝色** - 提示信息

## 功能对比

| 功能 | HTTP 模式 | MQTT 模式 |
|------|-----------|-----------|
| 发送通知 | ✅ | ✅ |
| 自定义应用 | ✅ | ✅ |
| 修改设置 | ✅ | ✅ |
| 快速预设 | ✅ | ✅ |
| 读取当前设置 | ✅ | ❌ |
| 刷新设置 | ✅ | ❌ |
| 重启设备 | ✅ | ✅ |
| 远程访问 | ❌ | ✅ |

## 常见问题

### 1. MQTT 无法连接

**问题**：点击"连接 MQTT"后一直显示"连接中"

**解决方案：**
1. 检查 MQTT 服务器地址是否正确
   - 必须以 `ws://` 开头
   - 端口必须是 9001（WebSocket 端口）
   - 例如：`ws://your-server.example.com:9001`

2. 检查 Mosquitto 是否启用了 WebSocket
   ```bash
   docker exec awtrix-mosquitto cat /mosquitto/config/mosquitto.conf | grep websockets
   ```
   应该看到：`protocol websockets`

3. 检查防火墙是否开放 9001 端口

4. 查看浏览器控制台（F12）的错误信息

### 2. MQTT 连接成功但消息未生效

**问题**：MQTT 显示已连接，但发送消息后 AWTRIX 没有反应

**解决方案：**
1. 检查 AWTRIX 设备是否已连接到 MQTT Broker
   - 在设备 Web 界面查看 MQTT 状态
   - 设备应该连接到：`your-server.example.com:1883`

2. 检查 MQTT 主题前缀是否一致
   - 网页配置：`awtrix`
   - 设备配置：应该也是 `awtrix`

3. 查看 Mosquitto 日志
   ```bash
   docker compose logs -f mosquitto
   ```

### 3. 混合模式使用

**问题**：能否同时使用 HTTP 和 MQTT？

**回答**：
可以随时切换模式，但不建议同时使用。推荐：
- **局域网内** - 使用 HTTP 模式
- **远程访问** - 切换到 MQTT 模式

### 4. WebSocket SSL/TLS

**问题**：如何使用 HTTPS 网页和 WSS（加密 WebSocket）？

**解决方案**：
1. 配置 Mosquitto 使用 SSL 证书
2. 网页地址改为 `wss://your-server.example.com:9001`
3. 参考 Mosquitto SSL 配置文档

### 5. 密码保存安全性

**问题**：MQTT 密码保存在哪里？

**回答**：
- 密码保存在浏览器的 localStorage 中
- 只在本地存储，不会上传到服务器
- 清除浏览器缓存会删除保存的配置

## 配置示例

### 示例 1: 局域网使用（HTTP 模式）

```
连接模式: HTTP (本地直连)
设备地址: http://192.168.1.4
```

### 示例 2: 远程访问（MQTT 模式）

```
连接模式: MQTT (远程控制)
MQTT 服务器: ws://your-server.example.com:9001
用户名: awtrix_user
密码: your_password
主题前缀: awtrix
```

### 示例 3: MQTT SSL 加密连接

```
MQTT 服务器: wss://mqtt.example.com:8084
用户名: secure_user
密码: strong_password
主题前缀: awtrix
```

## 技术细节

### MQTT 主题映射

网页发送的 MQTT 主题会按以下格式组织：

| 功能 | 网页操作 | MQTT 主题 |
|------|---------|-----------|
| 发送通知 | 发送显示 | `awtrix/notify` |
| 清除通知 | 清除显示 | `awtrix/notify/dismiss` |
| 修改设置 | 应用设置 | `awtrix/settings` |
| 修改亮度 | 应用亮度 | `awtrix/settings` |
| 快速预设 | 应用预设 | `awtrix/settings` |

### 连接参数

MQTT.js 连接选项：
```javascript
{
    clean: true,                    // 清除会话
    connectTimeout: 10000,          // 连接超时 10秒
    clientId: 'awtrix_web_XXXXX',  // 随机客户端 ID
    username: 'awtrix_user',        // 用户名
    password: 'your_password'       // 密码
}
```

## 安全建议

1. **启用密码认证**
   - 设置 `allow_anonymous false`
   - 使用强密码

2. **使用 SSL/TLS**
   - 生产环境建议使用 `wss://` 协议
   - 配置 SSL 证书

3. **限制访问**
   - 防火墙只开放必要端口
   - 使用 ACL 控制主题权限

4. **定期更新**
   - 更新 Mosquitto 版本
   - 更新密码

## 故障排查清单

当遇到问题时，按以下顺序检查：

- [ ] Mosquitto 容器是否运行：`docker compose ps`
- [ ] WebSocket 端口是否开放：`telnet your-server.example.com 9001`
- [ ] 配置文件是否正确：查看 `mosquitto.conf`
- [ ] 用户密码是否正确：重新创建用户
- [ ] AWTRIX 设备是否连接：查看设备 MQTT 状态
- [ ] 主题前缀是否一致：网页和设备都应该是 `awtrix`
- [ ] 浏览器控制台是否有错误：按 F12 查看
- [ ] Mosquitto 日志：`docker compose logs mosquitto`

## 相关资源

- [Mosquitto 官方文档](https://mosquitto.org/documentation/)
- [MQTT.js 文档](https://github.com/mqttjs/MQTT.js)
- [AWTRIX 3 官方文档](https://github.com/blueforcer/awtrix3)
- [HiveMQ WebSocket 客户端](https://www.hivemq.com/demos/websocket-client/)

---

**提示**：如果遇到问题，请先查看浏览器控制台（F12）和 Mosquitto 日志，通常会有详细的错误信息。
