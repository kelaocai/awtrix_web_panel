#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AWTRIX 3 发送信息示例
向本地 AWTRIX 3 服务器发送通知和自定义应用的演示代码
"""

import requests
import json
from config import get_awtrix_host

# AWTRIX 3 服务器地址 (从配置文件读取)
AWTRIX_HOST = get_awtrix_host()


def send_notification(text, icon=None, color=None, duration=5, sound=None):
    """
    发送一次性通知到 AWTRIX 3

    参数:
        text: 要显示的文本内容
        icon: 图标 ID (例如 "i001", "i005" 等)
        color: 文本颜色 (十六进制格式如 "#FF0000" 或 RGB 数组如 [255, 0, 0])
        duration: 显示时长(秒)
        sound: 声音文件名(RTTTL 或 MP3)
    """
    url = f"{AWTRIX_HOST}/api/notify"

    payload = {
        "text": text,
        "duration": duration
    }

    if icon:
        payload["icon"] = icon

    if color:
        payload["color"] = color

    if sound:
        payload["sound"] = sound

    try:
        response = requests.post(url, json=payload)
        if response.status_code == 200:
            print(f"✓ 通知发送成功: {text}")
        else:
            print(f"✗ 通知发送失败: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"✗ 发送失败: {str(e)}")


def send_custom_app(app_name, text, icon=None, color=None, rainbow=False):
    """
    发送自定义应用到 AWTRIX 3
    自定义应用会在应用循环中持续显示

    参数:
        app_name: 自定义应用名称
        text: 要显示的文本内容
        icon: 图标 ID
        color: 文本颜色
        rainbow: 是否启用彩虹效果
    """
    url = f"{AWTRIX_HOST}/api/custom"

    params = {"name": app_name}

    payload = {
        "text": text,
        "rainbow": rainbow
    }

    if icon:
        payload["icon"] = icon

    if color and not rainbow:  # rainbow 和 color 不能同时使用
        payload["color"] = color

    try:
        response = requests.post(url, params=params, json=payload)
        if response.status_code == 200:
            print(f"✓ 自定义应用发送成功: {app_name}")
        else:
            print(f"✗ 自定义应用发送失败: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"✗ 发送失败: {str(e)}")


def delete_custom_app(app_name):
    """
    删除自定义应用

    参数:
        app_name: 要删除的自定义应用名称
    """
    url = f"{AWTRIX_HOST}/api/custom"
    params = {"name": app_name}

    try:
        response = requests.post(url, params=params, json={})
        if response.status_code == 200:
            print(f"✓ 自定义应用已删除: {app_name}")
        else:
            print(f"✗ 删除失败: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"✗ 删除失败: {str(e)}")


def send_rainbow_text(text, duration=10):
    """
    发送彩虹效果的文本通知

    参数:
        text: 要显示的文本
        duration: 显示时长(秒)
    """
    url = f"{AWTRIX_HOST}/api/notify"

    payload = {
        "text": text,
        "rainbow": True,
        "duration": duration
    }

    try:
        response = requests.post(url, json=payload)
        if response.status_code == 200:
            print(f"✓ 彩虹文本发送成功: {text}")
        else:
            print(f"✗ 发送失败: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"✗ 发送失败: {str(e)}")


def set_indicator(indicator_num, color, blink=None, fade=None):
    """
    设置指示器颜色

    参数:
        indicator_num: 指示器编号 (1, 2, 或 3)
        color: RGB 数组 [r, g, b] 或十六进制颜色 "#RRGGBB"
        blink: 闪烁间隔(毫秒)
        fade: 淡入淡出间隔(毫秒)
    """
    url = f"{AWTRIX_HOST}/api/indicator{indicator_num}"

    payload = {"color": color}

    if blink:
        payload["blink"] = blink

    if fade:
        payload["fade"] = fade

    try:
        response = requests.post(url, json=payload)
        if response.status_code == 200:
            print(f"✓ 指示器 {indicator_num} 设置成功")
        else:
            print(f"✗ 设置失败: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"✗ 设置失败: {str(e)}")


def main():
    """主函数 - 演示各种功能"""

    print("=" * 50)
    print("AWTRIX 3 发送信息演示")
    print("=" * 50)

    # 示例 1: 发送简单通知
    print("\n【示例 1】发送简单文本通知:")
    send_notification("你好，AWTRIX 3！", duration=5)

    # 示例 2: 发送带图标和颜色的通知
    print("\n【示例 2】发送带图标和颜色的通知:")
    send_notification(
        text="温度警告",
        icon="i005",  # 使用图标 ID
        color="#FF0000",  # 红色
        duration=8
    )

    # 示例 3: 发送彩虹效果文本
    print("\n【示例 3】发送彩虹效果文本:")
    send_rainbow_text("Hello, AWTRIX 3!", duration=10)

    # 示例 4: 创建自定义应用
    print("\n【示例 4】创建自定义应用:")
    send_custom_app(
        app_name="myWeather",
        text="晴天 25°C",
        icon="i001",
        color="#00FF00"  # 绿色
    )

    # 示例 5: 创建彩虹效果的自定义应用
    print("\n【示例 5】创建彩虹效果的自定义应用:")
    send_custom_app(
        app_name="myRainbow",
        text="彩虹文字效果",
        rainbow=True
    )

    # 示例 6: 设置指示器
    print("\n【示例 6】设置指示器 (右上角红色闪烁):")
    set_indicator(1, [255, 0, 0], blink=500)

    # 示例 7: 使用 RGB 数组颜色
    print("\n【示例 7】使用 RGB 数组颜色:")
    send_notification(
        text="蓝色通知",
        color=[0, 0, 255],  # 蓝色 RGB
        duration=5
    )

    print("\n" + "=" * 50)
    print("演示完成！")
    print("=" * 50)

    # 如果需要删除自定义应用，可以取消以下注释:
    # print("\n删除自定义应用:")
    # delete_custom_app("myWeather")
    # delete_custom_app("myRainbow")


if __name__ == "__main__":
    main()
