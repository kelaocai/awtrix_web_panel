#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AWTRIX 3 简单测试脚本
快速发送一条测试消息到 AWTRIX 3 设备
"""

import requests
from config import get_awtrix_host

# AWTRIX 3 服务器地址 (从配置文件读取)
AWTRIX_HOST = get_awtrix_host()

# 发送一个简单的通知
url = f"{AWTRIX_HOST}/api/notify"
payload = {
    "text": "Hello AWTRIX 3!",
    "rainbow": True,
    "duration": 10
}

try:
    response = requests.post(url, json=payload)
    if response.status_code == 200:
        print("✓ 消息发送成功！")
        print(f"  文本: {payload['text']}")
        print(f"  效果: 彩虹")
        print(f"  时长: {payload['duration']} 秒")
    else:
        print(f"✗ 发送失败: {response.status_code}")
        print(f"  响应: {response.text}")
except requests.exceptions.ConnectionError:
    print(f"✗ 无法连接到 AWTRIX 3 服务器: {AWTRIX_HOST}")
    print("  请检查:")
    print("  1. AWTRIX 3 设备是否开机")
    print("  2. IP 地址是否正确")
    print("  3. 设备和电脑是否在同一网络")
except Exception as e:
    print(f"✗ 发生错误: {str(e)}")
