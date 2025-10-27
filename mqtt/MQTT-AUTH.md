# MQTT 认证配置说明

## 认证信息

- **用户名**: kelaocai
- **密码**: 3edc4rfv
- **MQTT 端口**: 1883
- **WebSocket 端口**: 9001（如需使用）

## 配置状态

✅ 已启用用户名密码认证
✅ 已禁用匿名连接
✅ 密码文件已同步（宿主机 ↔️ 容器）

## 测试结果

所有测试通过：
- ✓ 匿名连接被正确拒绝
- ✓ 错误密码被正确拒绝
- ✓ 正确凭据连接成功

## 使用方法

### Python 客户端示例

```python
import paho.mqtt.client as mqtt

client = mqtt.Client()
client.username_pw_set("kelaocai", "3edc4rfv")
client.connect("localhost", 1883, 60)

# 发布消息
client.publish("awtrix/notify", '{"text":"Hello"}')
```

### mosquitto_pub 命令行

```bash
# 发布消息
mosquitto_pub -h localhost -p 1883 \
  -u kelaocai -P 3edc4rfv \
  -t awtrix/notify \
  -m '{"text":"测试消息"}'

# 订阅主题
mosquitto_sub -h localhost -p 1883 \
  -u kelaocai -P 3edc4rfv \
  -t awtrix/#
```

### Node.js/JavaScript 示例

```javascript
const mqtt = require('mqtt');

const client = mqtt.connect('mqtt://localhost:1883', {
  username: 'kelaocai',
  password: '3edc4rfv'
});

client.on('connect', () => {
  client.publish('awtrix/notify', JSON.stringify({text: 'Hello'}));
});
```

## 管理用户

### 添加新用户

```bash
# 在容器中添加用户
docker exec awtrix-mosquitto mosquitto_passwd -b /mosquitto/config/passwd 新用户名 新密码

# 重启容器使生效
docker restart awtrix-mosquitto
```

### 删除用户

```bash
# 在容器中删除用户
docker exec awtrix-mosquitto mosquitto_passwd -D /mosquitto/config/passwd 用户名

# 重启容器使生效
docker restart awtrix-mosquitto
```

### 查看所有用户

```bash
# 查看密码文件（仅显示用户名，密码已加密）
cat mosquitto/config/passwd
```

## 配置文件位置

- 主配置: `mosquitto/config/mosquitto.conf`
- 密码文件: `mosquitto/config/passwd`
- Docker 配置: `docker-compose.yml`

## 测试脚本

运行认证测试：

```bash
bash test-auth.sh
```

## 注意事项

1. 密码文件使用 SHA-512 加密存储，安全性较高
2. 修改用户后需要重启容器
3. 生产环境建议使用更强的密码
4. 如需要外网访问，建议启用 TLS/SSL 加密

## 故障排查

### 连接被拒绝

```bash
# 查看容器日志
docker logs awtrix-mosquitto

# 检查密码文件
cat mosquitto/config/passwd

# 验证配置文件
docker exec awtrix-mosquitto cat /mosquitto/config/mosquitto.conf
```

### 重新配置认证

```bash
# 停止容器
docker compose down

# 删除旧密码文件
rm mosquitto/config/passwd

# 创建新密码文件
touch mosquitto/config/passwd

# 重启容器
docker compose up -d

# 添加用户
docker exec awtrix-mosquitto mosquitto_passwd -b /mosquitto/config/passwd kelaocai 3edc4rfv

# 重启使生效
docker restart awtrix-mosquitto
```
