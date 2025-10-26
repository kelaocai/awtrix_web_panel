"""
配置管理模块
从环境变量读取配置
"""
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """应用配置"""

    # API 服务配置
    API_HOST: str = "0.0.0.0"
    API_PORT: int = 8000
    API_TITLE: str = "AWTRIX MQTT API"
    API_VERSION: str = "1.0.0"

    # MQTT Broker 配置
    MQTT_BROKER_HOST: str = "mosquitto"
    MQTT_BROKER_PORT: int = 1883
    MQTT_USERNAME: str = ""
    MQTT_PASSWORD: str = ""
    MQTT_KEEPALIVE: int = 60

    # AWTRIX 设备配置
    AWTRIX_TOPIC_PREFIX: str = "awtrix"

    # API 认证（可选）
    API_KEY: str = ""

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
