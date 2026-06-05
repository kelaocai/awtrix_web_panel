#!/bin/bash

echo "=========================================="
echo "MQTT 认证测试脚本"
echo "=========================================="
echo ""

cd "$(dirname "$0")"

if [ -f .env ]; then
    # shellcheck disable=SC1091
    source .env
else
    echo "错误: .env 文件不存在，请先复制 .env.template 并运行 setup-auth.sh"
    exit 1
fi

if [ -z "${MQTT_USERNAME:-}" ] || [ -z "${MQTT_PASSWORD:-}" ]; then
    echo "错误: .env 中缺少 MQTT_USERNAME 或 MQTT_PASSWORD"
    exit 1
fi

# 测试 1: 尝试匿名连接（应该失败）
echo "测试 1: 尝试匿名连接（应该失败）..."
docker exec awtrix-mosquitto mosquitto_sub -h localhost -p 1883 -t test/topic -C 1 -W 3 2>&1 | grep -i "connection refused\|not authorized" && echo "✓ 匿名连接被正确拒绝" || echo "✗ 匿名连接测试失败"
echo ""

# 测试 2: 使用错误的密码（应该失败）
echo "测试 2: 使用错误的密码（应该失败）..."
docker exec awtrix-mosquitto mosquitto_sub -h localhost -p 1883 -t test/topic -u "$MQTT_USERNAME" -P wrongpassword -C 1 -W 3 2>&1 | grep -i "connection refused\|not authorized" && echo "✓ 错误密码被正确拒绝" || echo "✗ 错误密码测试失败"
echo ""

# 测试 3: 使用正确的用户名和密码（应该成功）
echo "测试 3: 使用正确的用户名和密码（应该成功）..."
echo "启动订阅者..."
docker exec -d awtrix-mosquitto mosquitto_sub -h localhost -p 1883 -t test/topic -u "$MQTT_USERNAME" -P "$MQTT_PASSWORD"

sleep 1

echo "发送测试消息..."
docker exec awtrix-mosquitto mosquitto_pub -h localhost -p 1883 -t test/topic -m "Hello MQTT" -u "$MQTT_USERNAME" -P "$MQTT_PASSWORD"

if [ $? -eq 0 ]; then
    echo "✓ 使用正确凭据连接成功"
else
    echo "✗ 使用正确凭据连接失败"
fi

echo ""
echo "=========================================="
echo "测试完成"
echo "=========================================="
echo ""
echo "用户名: $MQTT_USERNAME"
echo "密码: 已从 .env 读取（不在终端显示）"
echo "MQTT 端口: 1883"
