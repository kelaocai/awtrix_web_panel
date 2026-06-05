#!/bin/bash
# 重启 Mosquitto 服务以应用 WebSocket 配置

echo "🔄 正在重启 Mosquitto MQTT Broker..."

cd "$(dirname "$0")"

# 检查容器是否运行
if docker ps | grep -q awtrix-mosquitto; then
    echo "✓ 容器正在运行，重启中..."
    docker compose restart mosquitto
else
    echo "⚠️  容器未运行，启动中..."
    docker compose up -d mosquitto
fi

echo ""
echo "⏳ 等待服务启动..."
sleep 3

# 检查端口
echo ""
echo "📡 检查端口状态："
echo "  - 1883 (MQTT):"
if netstat -an 2>/dev/null | grep -q ":1883.*LISTEN" || ss -an 2>/dev/null | grep -q ":1883.*LISTEN"; then
    echo "    ✓ 已监听"
else
    echo "    ✗ 未监听"
fi

echo "  - 9001 (WebSocket):"
if netstat -an 2>/dev/null | grep -q ":9001.*LISTEN" || ss -an 2>/dev/null | grep -q ":9001.*LISTEN"; then
    echo "    ✓ 已监听"
else
    echo "    ✗ 未监听"
fi

echo ""
echo "📋 查看日志（最后 20 行）："
docker compose logs --tail=20 mosquitto

echo ""
echo "✅ 完成！"
echo ""
echo "💡 提示："
echo "  - MQTT 端口: 1883"
echo "  - WebSocket 端口: 9001"
echo "  - 网页配置: ws://<你的服务器地址>:9001"
echo ""
echo "查看实时日志: docker compose logs -f mosquitto"
