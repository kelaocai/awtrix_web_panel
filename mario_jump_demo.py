5#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AWTRIX 3 马里奥跳跃动画 Demo
在 AWTRIX 3 设备上显示马里奥跳跃动画
"""

import requests
import time
import base64
from io import BytesIO
from PIL import Image
from config import get_awtrix_host

# AWTRIX 3 服务器地址 (从配置文件读取)
AWTRIX_HOST = get_awtrix_host()


def create_mario_icon():
    """
    创建一个 8x8 像素的简化马里奥图标
    返回 Base64 编码的 JPEG 图片
    """
    # 创建 8x8 像素的图片
    img = Image.new('RGB', (8, 8), color='black')
    pixels = img.load()

    # 简化的马里奥像素图案 (红帽子、蓝衣服、皮肤色)
    # R = 红色帽子, B = 蓝色衣服, S = 皮肤色, K = 黑色/透明
    mario_pattern = [
        ['K', 'K', 'R', 'R', 'R', 'K', 'K', 'K'],  # 帽子
        ['K', 'R', 'R', 'R', 'R', 'R', 'K', 'K'],  # 帽子
        ['K', 'S', 'S', 'S', 'S', 'K', 'K', 'K'],  # 脸
        ['K', 'S', 'S', 'S', 'S', 'S', 'K', 'K'],  # 脸
        ['K', 'K', 'R', 'R', 'R', 'K', 'K', 'K'],  # 上衣
        ['K', 'R', 'R', 'B', 'R', 'R', 'K', 'K'],  # 上衣
        ['K', 'B', 'B', 'B', 'B', 'B', 'K', 'K'],  # 裤子
        ['K', 'S', 'K', 'K', 'K', 'S', 'K', 'K'],  # 脚
    ]

    # 颜色定义
    colors = {
        'R': (255, 0, 0),      # 红色
        'B': (0, 0, 255),      # 蓝色
        'S': (255, 220, 177),  # 皮肤色
        'K': (0, 0, 0)         # 黑色
    }

    # 绘制像素
    for y in range(8):
        for x in range(8):
            pixels[x, y] = colors[mario_pattern[y][x]]

    # 转换为 Base64
    buffer = BytesIO()
    img.save(buffer, format='JPEG', quality=95)
    img_base64 = base64.b64encode(buffer.getvalue()).decode()

    return img_base64


def mario_jump_animation():
    """
    马里奥跳跃动画 - 使用连续的通知创建跳跃效果
    """
    url = f"{AWTRIX_HOST}/api/notify"

    print("🎮 马里奥跳跃动画开始！")
    print("=" * 50)

    # 创建马里奥图标
    mario_icon = create_mario_icon()

    # 跳跃动画序��� - 模拟抛物线运动
    # 使用不同的 textOffset 和文本来模拟跳跃
    jump_sequence = [
        {"offset": 0, "text": "准备...", "color": "#FFFFFF"},
        {"offset": 2, "text": "起跳!", "color": "#FFFF00"},
        {"offset": 4, "text": "↑", "color": "#00FF00"},
        {"offset": 6, "text": "↑↑", "color": "#00FF00"},
        {"offset": 6, "text": "最高点!", "color": "#FF00FF"},
        {"offset": 4, "text": "↓", "color": "#FFA500"},
        {"offset": 2, "text": "↓↓", "color": "#FFA500"},
        {"offset": 0, "text": "着地!", "color": "#FFFF00"},
        {"offset": 0, "text": "Yahoo!", "color": "#FF0000"},
    ]

    for i, frame in enumerate(jump_sequence):
        payload = {
            "text": f" {frame['text']}",
            "icon": mario_icon,
            "color": frame['color'],
            "duration": 2,
            "pushIcon": 1 if i < 3 else 0,  # 前几帧图标跟随文本移动
            "textOffset": frame['offset']
        }

        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                print(f"  帧 {i+1}/{len(jump_sequence)}: {frame['text']} ✓")
            else:
                print(f"  帧 {i+1}/{len(jump_sequence)}: 发送失败 ✗")
        except Exception as e:
            print(f"  帧 {i+1}: 错误 - {str(e)}")

        time.sleep(0.8)  # 每帧间隔

    print("=" * 50)
    print("🎉 动画播放完成！")


def mario_rainbow_jump():
    """
    马里奥彩虹跳跃 - 带彩虹效果的跳跃
    """
    url = f"{AWTRIX_HOST}/api/notify"

    print("\n🌈 马里奥彩虹跳跃！")
    print("=" * 50)

    mario_icon = create_mario_icon()

    # 彩虹跳跃序列
    rainbow_sequence = [
        "It's-a me,",
        "Mario!",
        "Let's-a go!",
        "Yahoo!",
        "Wahoo!"
    ]

    for i, text in enumerate(rainbow_sequence):
        payload = {
            "text": f" {text}",
            "icon": mario_icon,
            "rainbow": True,
            "duration": 3,
            "pushIcon": 2  # 图标循环移动
        }

        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                print(f"  '{text}' ✓")
            time.sleep(2.5)
        except Exception as e:
            print(f"  错误: {str(e)}")

    print("=" * 50)
    print("✨ 彩虹跳跃完成！")


def mario_custom_app():
    """
    创建马里奥自定义应用 - 持续显示
    """
    url = f"{AWTRIX_HOST}/api/custom"
    params = {"name": "mario"}

    print("\n📱 创建马里奥自定义应用")
    print("=" * 50)

    mario_icon = create_mario_icon()

    payload = {
        "text": " Super Mario!",
        "icon": mario_icon,
        "rainbow": True,
        "pushIcon": 2,  # 图标跟随文本循环
        "repeat": -1    # 无限循环
    }

    try:
        response = requests.post(url, params=params, json=payload)
        if response.status_code == 200:
            print("✓ 马里奥自定义应用创建成功！")
            print("  应用名称: mario")
            print("  效果: 彩虹文字 + 循环滚动")
            print("\n  要删除此应用，运行: delete_mario_app()")
        else:
            print(f"✗ 创建失败: {response.status_code}")
    except Exception as e:
        print(f"✗ 错误: {str(e)}")

    print("=" * 50)


def delete_mario_app():
    """
    删除马里奥自定义应用
    """
    url = f"{AWTRIX_HOST}/api/custom"
    params = {"name": "mario"}

    try:
        response = requests.post(url, params=params, json={})
        if response.status_code == 200:
            print("✓ 马里奥应用已删除")
        else:
            print(f"✗ 删除失败: {response.status_code}")
    except Exception as e:
        print(f"✗ 错误: {str(e)}")


def mario_power_up():
    """
    马里奥吃蘑菇变大效果
    """
    url = f"{AWTRIX_HOST}/api/notify"

    print("\n🍄 马里奥吃蘑菇！")
    print("=" * 50)

    mario_icon = create_mario_icon()

    # 变身序列
    power_up_sequence = [
        {"text": "发现蘑菇!", "color": "#FFFFFF", "duration": 2},
        {"text": "🍄", "color": "#FF0000", "duration": 1.5},
        {"text": "变大中...", "color": "#FFFF00", "duration": 1.5},
        {"text": "POWER UP!", "rainbow": True, "duration": 3},
        {"text": "Super Mario!", "color": "#00FF00", "duration": 2.5}
    ]

    for i, frame in enumerate(power_up_sequence):
        payload = {
            "text": f" {frame['text']}",
            "icon": mario_icon,
            "duration": frame['duration']
        }

        if 'color' in frame:
            payload['color'] = frame['color']
        if 'rainbow' in frame:
            payload['rainbow'] = frame['rainbow']

        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                print(f"  {frame['text']} ✓")
            time.sleep(frame['duration'] - 0.3)
        except Exception as e:
            print(f"  错误: {str(e)}")

    print("=" * 50)
    print("💪 Power Up 完成！")


def main():
    """
    主菜单 - 选择不同的马里奥动画
    """
    print("\n" + "=" * 50)
    print("🎮 AWTRIX 3 马里奥动画演示 🎮")
    print("=" * 50)
    print("\n选择要播放的动画:")
    print("  1 - 马里奥跳跃动画")
    print("  2 - 马里奥彩虹跳跃")
    print("  3 - 创建马里奥自定义应用 (持续显示)")
    print("  4 - 马里奥吃蘑菇 Power Up")
    print("  5 - 播放全部动画")
    print("  0 - 退出")
    print("=" * 50)

    try:
        choice = input("\n请输入选项 (0-5): ").strip()

        if choice == '1':
            mario_jump_animation()
        elif choice == '2':
            mario_rainbow_jump()
        elif choice == '3':
            mario_custom_app()
        elif choice == '4':
            mario_power_up()
        elif choice == '5':
            print("\n🎬 播放全部动画序列...")
            mario_jump_animation()
            time.sleep(2)
            mario_power_up()
            time.sleep(2)
            mario_rainbow_jump()
            time.sleep(2)
            mario_custom_app()
        elif choice == '0':
            print("\n👋 再见！")
        else:
            print("\n❌ 无效选项，请重新运行程序")

    except KeyboardInterrupt:
        print("\n\n👋 程序已终止")
    except Exception as e:
        print(f"\n❌ 发生错误: {str(e)}")


if __name__ == "__main__":
    main()
