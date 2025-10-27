#!/bin/bash

echo "=========================================="
echo "MQTT 认证测试脚本"
echo "=========================================="
echo ""

# 测试 1: 尝试匿名连接（应该失败）
echo "测试 1: 尝试匿名连接（应该失败）..."
docker exec awtrix-mosquitto mosquitto_sub -h localhost -p 1883 -t test/topic -C 1 -W 3 2>&1 | grep -i "connection refused\|not authorized" && echo "✓ 匿名连接被正确拒绝" || echo "✗ 匿名连接测试失败"
echo ""

# 测试 2: 使用错误的密码（应该失败）
echo "测试 2: 使用错误的密码（应该失败）..."
docker exec awtrix-mosquitto mosquitto_sub -h localhost -p 1883 -t test/topic -u kelaocai -P wrongpassword -C 1 -W 3 2>&1 | grep -i "connection refused\|not authorized" && echo "✓ 错误密码被正确拒绝" || echo "✗ 错误密码测试失败"
echo ""

# 测试 3: 使用正确的用户名和密码（应该成功）
echo "测试 3: 使用正确的用户名和密码（应该成功）..."
echo "启动订阅者..."
docker exec -d awtrix-mosquitto mosquitto_sub -h localhost -p 1883 -t test/topic -u kelaocai -P 3edc4rfv

sleep 1

echo "发送测试消息..."
docker exec awtrix-mosquitto mosquitto_pub -h localhost -p 1883 -t test/topic -m "Hello MQTT" -u kelaocai -P 3edc4rfv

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
echo "用户名: kelaocai"
echo "密码: 3edc4rfv"
echo "MQTT 端口: 1883"
