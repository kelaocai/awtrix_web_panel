"""
MQTT 客户端封装
提供连接管理和消息发布功能
"""
import json
import logging
from typing import Optional, Dict, Any
import paho.mqtt.client as mqtt
from config import settings

logger = logging.getLogger(__name__)


class MQTTClient:
    """MQTT 客户端封装类"""

    def __init__(self):
        self.client: Optional[mqtt.Client] = None
        self.connected = False

    def connect(self) -> bool:
        """连接到 MQTT Broker"""
        try:
            self.client = mqtt.Client(client_id="awtrix_api", protocol=mqtt.MQTTv311)

            # 设置回调函数
            self.client.on_connect = self._on_connect
            self.client.on_disconnect = self._on_disconnect
            self.client.on_message = self._on_message

            # 如果配置了用户名和密码
            if settings.MQTT_USERNAME and settings.MQTT_PASSWORD:
                self.client.username_pw_set(
                    settings.MQTT_USERNAME, settings.MQTT_PASSWORD
                )

            # 连接到 Broker
            logger.info(
                f"正在连接到 MQTT Broker: {settings.MQTT_BROKER_HOST}:{settings.MQTT_BROKER_PORT}"
            )
            self.client.connect(
                settings.MQTT_BROKER_HOST,
                settings.MQTT_BROKER_PORT,
                settings.MQTT_KEEPALIVE,
            )

            # 启动网络循环（后台线程）
            self.client.loop_start()

            return True

        except Exception as e:
            logger.error(f"连接 MQTT Broker 失败: {e}")
            return False

    def disconnect(self):
        """断开 MQTT 连接"""
        if self.client:
            self.client.loop_stop()
            self.client.disconnect()
            self.connected = False
            logger.info("已断开 MQTT 连接")

    def publish(self, topic: str, payload: Dict[str, Any], qos: int = 0) -> bool:
        """
        发布消息到 MQTT 主题

        Args:
            topic: MQTT 主题
            payload: 消息内容（字典）
            qos: QoS 级别 (0, 1, 2)

        Returns:
            是否发送成功
        """
        if not self.connected:
            logger.error("MQTT 未连接，无法发送消息")
            return False

        try:
            # 将字典转换为 JSON 字符串
            message = json.dumps(payload, ensure_ascii=False)

            # 发布消息
            result = self.client.publish(topic, message, qos=qos)

            if result.rc == mqtt.MQTT_ERR_SUCCESS:
                logger.info(f"消息已发送到主题 {topic}: {message}")
                return True
            else:
                logger.error(f"消息发送失败: {result.rc}")
                return False

        except Exception as e:
            logger.error(f"发送消息时出错: {e}")
            return False

    def _on_connect(self, client, userdata, flags, rc):
        """连接回调"""
        if rc == 0:
            self.connected = True
            logger.info("✓ MQTT Broker 连接成功")
        else:
            self.connected = False
            logger.error(f"✗ MQTT Broker 连接失败，错误码: {rc}")

    def _on_disconnect(self, client, userdata, rc):
        """断开连接回调"""
        self.connected = False
        if rc != 0:
            logger.warning(f"意外断开连接，错误码: {rc}")
        else:
            logger.info("正常断开连接")

    def _on_message(self, client, userdata, msg):
        """消息接收回调"""
        logger.debug(f"收到消息 - 主题: {msg.topic}, 内容: {msg.payload.decode()}")


# 全局 MQTT 客户端实例
mqtt_client = MQTTClient()
