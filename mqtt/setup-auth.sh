#!/bin/bash

# MQTT 认证配置脚本
# 用于为 Mosquitto 创建用户名密码

set -e

echo "=================================="
echo "配置 MQTT 用户认证"
echo "=================================="

# 切换到脚本所在目录
cd "$(dirname "$0")"

# 从 .env 文件读取配置
if [ -f .env ]; then
    source .env
else
    echo "错误: .env 文件不存在"
    exit 1
fi

# 检查容器是否运行
if ! docker ps | grep -q awtrix-mosquitto; then
    echo "错误: awtrix-mosquitto 容器未运行"
    echo "请先运行: docker compose up -d"
    exit 1
fi

if [ -z "${MQTT_USERNAME:-}" ] || [ -z "${MQTT_PASSWORD:-}" ]; then
    echo "错误: 请先在 .env 中设置 MQTT_USERNAME 和 MQTT_PASSWORD"
    exit 1
fi

MQTT_USER="$MQTT_USERNAME"
MQTT_PASS="$MQTT_PASSWORD"

echo "正在创建 MQTT 用户: $MQTT_USER"

# 创建密码文件
docker exec awtrix-mosquitto mosquitto_passwd -c -b /mosquitto/config/passwd "$MQTT_USER" "$MQTT_PASS"

# 验证文件创建
if [ -f mosquitto/config/passwd ]; then
    echo "✓ 密码文件创建成功"
    echo ""
    echo "文件位置: $(pwd)/mosquitto/config/passwd"
    ls -lh mosquitto/config/passwd
else
    echo "✗ 密码文件创建失败"
    exit 1
fi

echo ""
echo "=================================="
echo "配置完成！"
echo "=================================="
echo ""
echo "MQTT 认证信息:"
echo "  用户名: $MQTT_USER"
echo "  密码: 已从 .env 读取（不在终端显示）"
echo ""
echo "下一步: 重启 MQTT 服务"
echo "  docker compose restart mosquitto"
echo ""
echo "AWTRIX 设备配置:"
echo "  MQTT Broker: <你的服务器地址或局域网 IP>"
echo "  Port: 1883"
echo "  Username: $MQTT_USER"
echo "  Password: <.env 中的 MQTT_PASSWORD>"
echo "  Prefix: awtrix"
echo ""
