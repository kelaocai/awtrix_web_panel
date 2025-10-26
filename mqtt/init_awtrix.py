#!/usr/bin/env python3
"""
AWTRIX 初始化脚本
在 MQTT 连接后，自动配置 AWTRIX 设备，确保时钟等默认应用正常显示
"""

import requests
import sys
import time

# 配置参数
API_URL = "http://localhost:8000"
API_KEY = ""  # 如果设置了 API Key，在这里填写

# 默认设置：确保时钟正常显示
DEFAULT_SETTINGS = {
    # 启用内置应用
    "TIM": True,      # 时间应用
    "DAT": False,      # 日期应用
    "TEMP": False,    # 温度应用（如果有传感器可设为 True）
    "HUM": False,     # 湿度应用（如果有传感器可设为 True）
    "BAT": False,     # 电池应用（如果是电池供电可设为 True）

    # 显示设置
    "ATIME": 7,       # 每个应用显示 7 秒
    "ATRANS": True,   # 启用自动切换
    "TMODE": 1,       # 时间模式：时间 + 日历 + 底部星期条

    # 亮度设置
    "BRI": 100,       # 亮度（0-255）
    "ABRI": False,    # 关闭自动亮度（避免某些设备卡死）

    # 滚动速度
    "SSPEED": 100,    # 滚动速度 100%
}


def wait_for_api(max_retries=30, delay=2):
    """等待 API 服务就绪"""
    print("等待 API 服务启动...")

    for i in range(max_retries):
        try:
            response = requests.get(f"{API_URL}/health", timeout=5)
            if response.status_code == 200:
                data = response.json()
                if data.get("success"):
                    print("✓ API 服务已就绪")
                    return True
        except requests.exceptions.RequestException:
            pass

        print(f"  [{i+1}/{max_retries}] 等待中...")
        time.sleep(delay)

    print("✗ API 服务启动超时")
    return False


def apply_settings():
    """应用默认设置"""
    print("\n正在配置 AWTRIX 设备...")

    headers = {
        "Content-Type": "application/json"
    }

    if API_KEY:
        headers["X-Api-Key"] = API_KEY

    try:
        response = requests.post(
            f"{API_URL}/settings",
            json=DEFAULT_SETTINGS,
            headers=headers,
            timeout=10
        )

        if response.status_code == 200:
            print("✓ 设置已成功应用")
            print("\n当前配置：")
            for key, value in DEFAULT_SETTINGS.items():
                print(f"  {key}: {value}")
            return True
        else:
            print(f"✗ 设置应用失败: {response.status_code}")
            print(f"  响应: {response.text}")
            return False

    except requests.exceptions.RequestException as e:
        print(f"✗ 请求失败: {e}")
        return False


def main():
    """主函数"""
    print("=" * 60)
    print("AWTRIX 初始化脚本")
    print("=" * 60)

    # 1. 等待 API 服务就绪
    if not wait_for_api():
        print("\n❌ 初始化失败：API 服务未就绪")
        print("请检查 Docker 容器是否正常运行：docker compose ps")
        sys.exit(1)

    # 2. 应用默认设置
    if not apply_settings():
        print("\n❌ 初始化失败：无法应用设置")
        print("请检查：")
        print("  1. AWTRIX 设备是否已连接到 MQTT Broker")
        print("  2. MQTT Broker 是否正常运行")
        print("  3. API 服务日志：docker compose logs awtrix-api")
        sys.exit(1)

    print("\n" + "=" * 60)
    print("✓ 初始化完成！")
    print("=" * 60)
    print("\n提示：")
    print("  - 时钟应用已启用，设备应正常显示时间")
    print("  - 每个应用显示 7 秒后自动切换")
    print("  - 如需调整，请编辑此脚本中的 DEFAULT_SETTINGS")
    print("\n查看 API 文档: http://localhost:8000/docs")


if __name__ == "__main__":
    main()
