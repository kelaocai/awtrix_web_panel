# awtrix_web_panel

[English](README.md)

`awtrix_web_panel` 是一个面向 [AWTRIX 3](https://github.com/blueforcer/awtrix3)
设备的本地优先 Web 控制面板，并提供可选的 MQTT 远程控制桥接服务。

项目包含一个可直接在浏览器打开的控制面板，以及基于 Mosquitto + FastAPI
的 Docker Compose 部署方案。你可以在局域网内通过 HTTP 直连设备，也可以通过
MQTT WebSocket 远程控制设备。

## 真实截图与上手引导

下面这张图来自真实网页控制面板，并加上了红色箭头和编号说明。示例里的本地设备地址是
`http://192.168.2.183`。

![awtrix_web_panel 标注截图](docs/assets/awtrix_web_panel_guide.png)

上手流程：

1. 填入 AWTRIX 设备地址。
2. 本地局域网控制保持 HTTP 模式，远程控制切换到 MQTT。
3. 输入要显示的文字，设置颜色、图标和显示时长后发送。
4. 使用预设和设置卡片快速调整时钟布局、亮度和内置应用。

## 功能特性

- AWTRIX 3 浏览器控制面板。
- HTTP 模式：适合同一局域网内直接控制设备。
- MQTT 模式：适合通过自托管 Broker 远程控制。
- 支持自定义文字、颜色、图标、循环、常驻显示和显示时长。
- 提供常用显示预设和内置应用开关。
- Docker Compose 部署 Mosquitto 与 HTTP API 桥接服务。
- FastAPI 服务支持可选 `X-Api-Key` 认证。

## 项目结构

```text
awtrix_web_panel/
├── web_panel/
│   ├── awtrix_web_panel_offline.html
│   └── README.md
├── mqtt/
│   ├── docker-compose.yml
│   ├── .env.template
│   ├── setup-auth.sh
│   ├── test-auth.sh
│   ├── mosquitto/
│   │   ├── config/mosquitto.conf
│   │   ├── data/.gitkeep
│   │   └── log/.gitkeep
│   └── api/
│       ├── Dockerfile
│       ├── main.py
│       ├── mqtt_client.py
│       └── requirements.txt
├── docs/
└── config.json.template
```

## 快速开始：Web 控制面板

用浏览器打开 `web_panel/awtrix_web_panel_offline.html`。

局域网 HTTP 模式：

1. 选择 HTTP 模式。
2. 输入 AWTRIX 设备地址，例如 `http://192.168.2.183`。
3. 点击刷新设置，然后使用控制面板。

远程 MQTT 模式：

1. 按下方步骤部署 MQTT 服务。
2. 在控制面板中切换到 MQTT 模式。
3. 输入 WebSocket Broker 地址，例如 `ws://your-server.example.com:9001`。
4. 输入 MQTT 用户名、密码和主题前缀。

## 快速开始：MQTT 服务

```bash
cd mqtt
cp .env.template .env
```

编辑 `.env`，至少修改：

- `MQTT_USERNAME`
- `MQTT_PASSWORD`
- `AWTRIX_TOPIC_PREFIX`
- `API_KEY`，如果 HTTP API 会暴露到非可信网络

启动服务并生成 Mosquitto 密码文件：

```bash
docker compose up -d
./setup-auth.sh
docker compose restart mosquitto awtrix-api
```

检查 API：

```bash
curl http://localhost:8000/health
```

发送通知：

```bash
curl -X POST http://localhost:8000/notify \
  -H "Content-Type: application/json" \
  -H "X-Api-Key: your_api_key_if_configured" \
  -d '{
    "text": "Hello AWTRIX!",
    "color": "#00FF00",
    "icon": 1234
  }'
```

## 安全说明

- 不要提交 `.env`、`config.json` 或 `mqtt/mosquitto/config/passwd`。
- 首次部署前必须修改 `.env.template` 中的占位密码。
- 远程访问 MQTT WebSocket 时建议使用 `wss://` 和 TLS 终止。
- 如果 FastAPI 服务暴露到非可信网络，请设置 `API_KEY`。
- 生产环境建议通过防火墙限制来源 IP。

## 更多文档

- [Web 控制面板说明](web_panel/README.md)
- [MQTT 部署指南](docs/MQTT_SETUP.md)
- [MQTT 认证指南](mqtt/MQTT-AUTH.md)

## 贡献

欢迎提交 issue 和 pull request。提交前请阅读 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 许可证

本项目基于 MIT 许可证开源，详见 [LICENSE](LICENSE)。
