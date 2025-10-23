#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AWTRIX 3 时间设置工具
修复 AWTRIX 3 的 NTP 服务器和时区设置
"""

import requests
import json
from config import get_awtrix_host

# AWTRIX 3 服务器地址 (从配置文件读取)
AWTRIX_HOST = get_awtrix_host()


def get_current_settings():
    """
    获取当前设备设置
    """
    url = f"{AWTRIX_HOST}/api/settings"

    try:
        response = requests.get(url)
        if response.status_code == 200:
            settings = response.json()
            print("✓ 当前设置获取成功:")
            print(json.dumps(settings, indent=2, ensure_ascii=False))
            return settings
        else:
            print(f"✗ 获取设置失败: {response.status_code}")
            return None
    except Exception as e:
        print(f"✗ 错误: {str(e)}")
        return None


def get_stats():
    """
    获取设备状态信息（包括当前时间）
    """
    url = f"{AWTRIX_HOST}/api/stats"

    try:
        response = requests.get(url)
        if response.status_code == 200:
            stats = response.json()
            print("\n📊 当前设备状态:")
            if 'time' in stats:
                print(f"  设备显示时间: {stats.get('time', 'N/A')}")
            if 'uptime' in stats:
                print(f"  运行时间: {stats.get('uptime', 'N/A')} 秒")
            if 'wifi_signal' in stats:
                print(f"  WiFi 信号: {stats.get('wifi_signal', 'N/A')} dBm")
            return stats
        else:
            print(f"✗ 获取状态失败: {response.status_code}")
            return None
    except Exception as e:
        print(f"✗ 错误: {str(e)}")
        return None


def show_ntp_info():
    """
    显示中国常用的 NTP 服务器信息
    """
    print("\n" + "=" * 60)
    print("🌐 中国常用 NTP 授时服务器")
    print("=" * 60)
    print("\n推荐使用以下 NTP 服务器之一:\n")

    ntp_servers = [
        ("ntp.aliyun.com", "阿里云公共NTP服务器（推荐）"),
        ("ntp.tencent.com", "腾讯公共NTP服务器"),
        ("cn.ntp.org.cn", "中国NTP快速访问项目"),
        ("ntp1.aliyun.com", "阿里云NTP服务器1"),
        ("ntp2.aliyun.com", "阿里云NTP服务器2"),
        ("time.pool.aliyun.com", "阿里云时间池"),
        ("cn.pool.ntp.org", "中国NTP服务器池"),
        ("pool.ntp.org", "全球NTP服务器池"),
    ]

    for i, (server, desc) in enumerate(ntp_servers, 1):
        print(f"  {i}. {server:25s} - {desc}")

    print("\n" + "=" * 60)
    print("🌏 中国时区信息")
    print("=" * 60)
    print("  时区: Asia/Shanghai (CST)")
    print("  UTC 偏移: +8 小时")
    print("  时区字符串: CST-8")
    print("=" * 60)


def check_web_interface():
    """
    检查 Web 界面是否可访问
    """
    print("\n" + "=" * 60)
    print("🌐 AWTRIX 3 Web 配置界面")
    print("=" * 60)

    try:
        response = requests.get(AWTRIX_HOST, timeout=5)
        if response.status_code == 200:
            print(f"✓ Web 界面可访问: {AWTRIX_HOST}")
            print("\n推荐的配置方法:")
            print("  1. 在浏览器中打开: " + AWTRIX_HOST)
            print("  2. 进入 Settings（设置）页面")
            print("  3. 找到 Time Settings（时间设置）")
            print("  4. 设置以下参数:")
            print("     - NTP Server: ntp.aliyun.com")
            print("     - Timezone: Asia/Shanghai 或 CST-8")
            print("     - Timezone Offset: 8 (如果需要手动设置)")
            print("  5. 保存设置并重启设备")
            return True
        else:
            print(f"⚠ Web 界面状态异常: {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ 无法访问 Web 界面: {str(e)}")
        return False
    finally:
        print("=" * 60)


def create_dev_json_template():
    """
    创建 dev.json 配置文件模板
    """
    print("\n" + "=" * 60)
    print("📄 创建 dev.json 配置模板")
    print("=" * 60)

    # 注意：AWTRIX 3 的时区和 NTP 配置通常在 DoNotTouch.json 中
    # dev.json 主要用于其他开发设置
    template = {
        "_comment": "AWTRIX 3 开发配置文件",
        "_note_1": "NTP 和时区设置通常在 Web 界面或 DoNotTouch.json 中配置",
        "_note_2": "修改后需要重启设备才能生效",
        "hostname": "awtrix",
        "temp_offset": -9,
        "hum_offset": 0,
        "stats_interval": 10000,
    }

    filename = "dev.json.template"
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(template, f, indent=2, ensure_ascii=False)
        print(f"✓ 模板文件已创建: {filename}")
        print("\n说明:")
        print("  - 此文件仅供参考")
        print("  - 时间设置建议通过 Web 界面配置")
        print("  - 如需上传配置文件，请参考 AWTRIX 3 官方文档")
    except Exception as e:
        print(f"✗ 创建文件失败: {str(e)}")

    print("=" * 60)


def send_test_notification():
    """
    发送测试通知以验证时间显示
    """
    import datetime

    url = f"{AWTRIX_HOST}/api/notify"

    # 获取当前系统时间
    current_time = datetime.datetime.now().strftime("%H:%M:%S")
    current_date = datetime.datetime.now().strftime("%Y-%m-%d")

    payload = {
        "text": f"本地时间: {current_time}",
        "color": "#00FF00",
        "duration": 10
    }

    try:
        print("\n📤 发送测试通知...")
        print(f"   当前系统时间: {current_date} {current_time}")
        response = requests.post(url, json=payload)
        if response.status_code == 200:
            print("✓ 测试通知已发送")
            print("   请对比 AWTRIX 显示的时间和系统时间是否一致")
        else:
            print(f"✗ 发送失败: {response.status_code}")
    except Exception as e:
        print(f"✗ 错误: {str(e)}")


def main():
    """
    主函数
    """
    print("\n" + "=" * 60)
    print("⏰ AWTRIX 3 时间设置修复工具")
    print("=" * 60)

    print("\n正在检查设备...")

    # 1. 获取当前状态
    print("\n【步骤 1】获取设备状态")
    stats = get_stats()

    # 2. 显示 NTP 服务器信息
    show_ntp_info()

    # 3. 检查 Web 界面
    print("\n【步骤 2】检查 Web 配置界面")
    web_ok = check_web_interface()

    # 4. 创建配置模板
    print("\n【步骤 3】生成配置参考")
    create_dev_json_template()

    # 5. 发送测试通知
    print("\n【步骤 4】发送测试通知")
    send_test_notification()

    # 总结
    print("\n" + "=" * 60)
    print("📋 配置建议总结")
    print("=" * 60)
    print("\n✅ 推荐配置步骤:")
    print("\n1. 通过 Web 界面配置（最简单）:")
    print(f"   访问: {AWTRIX_HOST}")
    print("   设置 NTP Server: ntp.aliyun.com")
    print("   设置 Timezone: Asia/Shanghai")
    print("")
    print("2. 或者通过配置文件（高级）:")
    print("   编辑 DoNotTouch.json 文件")
    print("   设置正确的 NTP 服务器和时区")
    print("   重启设备")
    print("")
    print("3. 验证时间:")
    print("   对比 AWTRIX 显示时间与测试通知中的时间")
    print("   如果相差 8 小时，说明时区未正确设置")
    print("")
    print("📖 更多信息:")
    print("   AWTRIX 3 文档: https://blueforcer.github.io/awtrix3/")
    print("=" * 60)

    # 询问用户是否需要额外操作
    print("\n其他功能:")
    print("  1 - 重新获取设备状态")
    print("  2 - 重新发送测试通知")
    print("  0 - 退出")

    try:
        choice = input("\n请选择 (0-2): ").strip()
        if choice == '1':
            get_stats()
        elif choice == '2':
            send_test_notification()
    except KeyboardInterrupt:
        print("\n\n👋 程序已退出")
    except Exception as e:
        print(f"\n❌ 错误: {str(e)}")


if __name__ == "__main__":
    main()
