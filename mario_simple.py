#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AWTRIX 3 马里奥简单跳跃动画
不需要 PIL 库的简化版本，使用 ASCII 艺术和表情符号
"""

import requests
import time
from config import get_awtrix_host

# AWTRIX 3 服务器地址 (从配置文件读取)
AWTRIX_HOST = get_awtrix_host()


def simple_mario_jump():
    """
    简单的马里奥跳跃动画 - 使用文字和颜色
    """
    url = f"{AWTRIX_HOST}/api/notify"

    print("🎮 马里奥跳跃动画开始！")
    print("=" * 50)

    # 跳跃动画序列
    jump_frames = [
        # 准备阶段
        {
            "text": "  M  ",
            "color": "#FF0000",
            "duration": 1,
            "desc": "准备"
        },
        # 起跳
        {
            "text": "  M↗ ",
            "color": "#FF4500",
            "duration": 0.8,
            "desc": "起跳"
        },
        # 上升
        {
            "text": "   M",
            "color": "#FFD700",
            "duration": 0.7,
            "desc": "上升"
        },
        {
            "text": "    M",
            "color": "#FFFF00",
            "duration": 0.7,
            "desc": "继续上升"
        },
        # 最高点
        {
            "text": "     M",
            "color": "#00FF00",
            "duration": 0.8,
            "desc": "最高点"
        },
        # 下降
        {
            "text": "    M",
            "color": "#FFA500",
            "duration": 0.7,
            "desc": "下降"
        },
        {
            "text": "   M",
            "color": "#FF8C00",
            "duration": 0.7,
            "desc": "继续���降"
        },
        # 着地
        {
            "text": "  M↘ ",
            "color": "#FF6347",
            "duration": 0.8,
            "desc": "即将着地"
        },
        {
            "text": "  M  ",
            "color": "#FF0000",
            "duration": 1,
            "desc": "着地"
        },
        # 庆祝
        {
            "text": "Yahoo!",
            "rainbow": True,
            "duration": 2,
            "desc": "庆祝"
        }
    ]

    for i, frame in enumerate(jump_frames):
        payload = {
            "text": frame["text"],
            "duration": frame["duration"]
        }

        if "color" in frame:
            payload["color"] = frame["color"]
        if "rainbow" in frame:
            payload["rainbow"] = frame["rainbow"]

        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                print(f"  帧 {i+1:2d}/{len(jump_frames)}: {frame['desc']:12s} ✓")
            else:
                print(f"  帧 {i+1:2d}: 发送失败 ✗")
        except Exception as e:
            print(f"  帧 {i+1}: 错误 - {str(e)}")

        time.sleep(frame["duration"] * 0.8)

    print("=" * 50)
    print("🎉 跳跃完成！")


def mario_coin_collect():
    """
    马里奥收集金币动画
    """
    url = f"{AWTRIX_HOST}/api/notify"

    print("\n💰 马里奥收集金币！")
    print("=" * 50)

    coin_sequence = [
        {"text": "M    ○", "color": "#FF0000", "duration": 0.8},
        {"text": " M   ○", "color": "#FF0000", "duration": 0.7},
        {"text": "  M  ○", "color": "#FF0000", "duration": 0.7},
        {"text": "   M ○", "color": "#FF0000", "duration": 0.7},
        {"text": "    M○", "color": "#FF0000", "duration": 0.7},
        {"text": "   💰M", "color": "#FFD700", "duration": 1.5},
        {"text": "+100!", "color": "#FFFF00", "duration": 1.5},
        {"text": "Coin!", "rainbow": True, "duration": 2}
    ]

    for i, frame in enumerate(coin_sequence):
        payload = {
            "text": frame["text"],
            "duration": frame["duration"]
        }

        if "color" in frame:
            payload["color"] = frame["color"]
        if "rainbow" in frame:
            payload["rainbow"] = frame["rainbow"]

        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                print(f"  帧 {i+1}/{len(coin_sequence)} ✓")
            time.sleep(frame["duration"] * 0.8)
        except Exception as e:
            print(f"  错误: {str(e)}")

    print("=" * 50)
    print("💰 收集完成！")


def mario_run():
    """
    马里奥奔跑动画
    """
    url = f"{AWTRIX_HOST}/api/notify"

    print("\n🏃 马里奥奔跑！")
    print("=" * 50)

    run_sequence = [
        {"text": "M", "color": "#FF0000"},
        {"text": " M→", "color": "#FF0000"},
        {"text": "  M→", "color": "#FF2200"},
        {"text": "   M→", "color": "#FF4400"},
        {"text": "    M→", "color": "#FF6600"},
        {"text": "     M→", "color": "#FF8800"},
        {"text": "      M→", "color": "#FFAA00"},
        {"text": "       M→→", "color": "#FFCC00"},
        {"text": "Fast!", "rainbow": True}
    ]

    for i, frame in enumerate(run_sequence):
        payload = {
            "text": frame["text"],
            "duration": 0.5 if i < len(run_sequence) - 1 else 2
        }

        if "color" in frame:
            payload["color"] = frame["color"]
        if "rainbow" in frame:
            payload["rainbow"] = frame["rainbow"]

        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                print(f"  步骤 {i+1}/{len(run_sequence)} ✓")
            time.sleep(0.4 if i < len(run_sequence) - 1 else 1.5)
        except Exception as e:
            print(f"  错误: {str(e)}")

    print("=" * 50)
    print("🏁 奔跑完成！")


def mario_power_stars():
    """
    马里奥收集星星 - 无敌状态
    """
    url = f"{AWTRIX_HOST}/api/notify"

    print("\n⭐ 马里奥获得星星！")
    print("=" * 50)

    star_sequence = [
        {"text": "M    ⭐", "color": "#FF0000", "duration": 0.6},
        {"text": " M   ⭐", "color": "#FF0000", "duration": 0.5},
        {"text": "  M  ⭐", "color": "#FF0000", "duration": 0.5},
        {"text": "   M ⭐", "color": "#FF0000", "duration": 0.5},
        {"text": "    M⭐", "color": "#FF0000", "duration": 0.5},
        {"text": "   ✨M✨", "rainbow": True, "duration": 2},
        {"text": "Invincible!", "rainbow": True, "duration": 3},
        {"text": "⭐STAR⭐", "rainbow": True, "duration": 2}
    ]

    for i, frame in enumerate(star_sequence):
        payload = {
            "text": frame["text"],
            "duration": frame["duration"]
        }

        if "color" in frame:
            payload["color"] = frame["color"]
        if "rainbow" in frame:
            payload["rainbow"] = frame["rainbow"]

        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                print(f"  {frame['text']:15s} ✓")
            time.sleep(frame["duration"] * 0.7)
        except Exception as e:
            print(f"  错误: {str(e)}")

    print("=" * 50)
    print("✨ 无敌状态启动！")


def mario_game_start():
    """
    马里奥游戏开始画面
    """
    url = f"{AWTRIX_HOST}/api/notify"

    print("\n🎮 游戏开始！")
    print("=" * 50)

    start_sequence = [
        {"text": "MARIO", "color": "#FF0000", "duration": 2},
        {"text": "WORLD 1-1", "color": "#FFFFFF", "duration": 2},
        {"text": "Ready?", "color": "#FFFF00", "duration": 1.5},
        {"text": "3", "color": "#FF0000", "duration": 1},
        {"text": "2", "color": "#FFFF00", "duration": 1},
        {"text": "1", "color": "#00FF00", "duration": 1},
        {"text": "GO!", "rainbow": True, "duration": 2},
        {"text": "Let's-a go!", "rainbow": True, "duration": 2}
    ]

    for frame in start_sequence:
        payload = {
            "text": frame["text"],
            "duration": frame["duration"]
        }

        if "color" in frame:
            payload["color"] = frame["color"]
        if "rainbow" in frame:
            payload["rainbow"] = frame["rainbow"]

        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                print(f"  {frame['text']:12s} ✓")
            time.sleep(frame["duration"] * 0.8)
        except Exception as e:
            print(f"  错误: {str(e)}")

    print("=" * 50)
    print("🎮 开始冒险！")


def main():
    """
    主菜单
    """
    print("\n" + "=" * 50)
    print("🎮 AWTRIX 3 超级马里奥动画集 🎮")
    print("=" * 50)
    print("\n选择要播放的动画:")
    print("  1 - 🦘 马里奥跳跃")
    print("  2 - 💰 收集金币")
    print("  3 - 🏃 马里奥奔跑")
    print("  4 - ⭐ 获得星星 (无敌)")
    print("  5 - 🎮 游戏开始")
    print("  6 - 🎬 播放全部动画")
    print("  0 - 👋 退出")
    print("=" * 50)

    try:
        choice = input("\n请输入选项 (0-6): ").strip()

        if choice == '1':
            simple_mario_jump()
        elif choice == '2':
            mario_coin_collect()
        elif choice == '3':
            mario_run()
        elif choice == '4':
            mario_power_stars()
        elif choice == '5':
            mario_game_start()
        elif choice == '6':
            print("\n🎬 播放完整动画序列...\n")
            mario_game_start()
            time.sleep(1)
            simple_mario_jump()
            time.sleep(1)
            mario_run()
            time.sleep(1)
            mario_coin_collect()
            time.sleep(1)
            mario_power_stars()
            print("\n🎉 全部动画播放完毕！")
        elif choice == '0':
            print("\n👋 Thank you! So long!")
        else:
            print("\n❌ 无效选项")

    except KeyboardInterrupt:
        print("\n\n👋 Game Over!")
    except requests.exceptions.ConnectionError:
        print(f"\n❌ 无法连接到 AWTRIX 3: {AWTRIX_HOST}")
        print("   请检查设备是否开启以及 IP 地址是否正确")
    except Exception as e:
        print(f"\n❌ 错误: {str(e)}")


if __name__ == "__main__":
    main()
