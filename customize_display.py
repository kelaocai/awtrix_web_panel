#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AWTRIX 3 显示设置工具
自定义 AWTRIX 3 的默认显示内容和样式
"""

import requests
import json
from config import get_awtrix_host

# AWTRIX 3 服务器地址 (从配置文件读取)
AWTRIX_HOST = get_awtrix_host()


def get_current_settings():
    """获取当前设置"""
    url = f"{AWTRIX_HOST}/api/settings"
    try:
        response = requests.get(url)
        if response.status_code == 200:
            return response.json()
        return None
    except Exception as e:
        print(f"✗ 获取设置失败: {str(e)}")
        return None


def get_app_loop():
    """获取当前应用循环列表"""
    url = f"{AWTRIX_HOST}/api/loop"
    try:
        response = requests.get(url)
        if response.status_code == 200:
            return response.json()
        return None
    except Exception as e:
        print(f"✗ 获取应用列表失败: {str(e)}")
        return None


def apply_settings(settings):
    """应用设置"""
    url = f"{AWTRIX_HOST}/api/settings"
    try:
        response = requests.post(url, json=settings)
        if response.status_code == 200:
            return True
        else:
            print(f"✗ 应用设置失败: {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ 错误: {str(e)}")
        return False


def show_current_settings():
    """显示当前设置"""
    print("\n" + "=" * 60)
    print("📊 当前设置")
    print("=" * 60)

    settings = get_current_settings()
    if settings:
        print("\n【基本设置】")
        print(f"  亮度 (BRI): {settings.get('BRI', 'N/A')}")
        print(f"  自动亮度 (ABRI): {settings.get('ABRI', 'N/A')}")
        print(f"  自动切换 (ATRANS): {settings.get('ATRANS', 'N/A')}")
        print(f"  应用显示时长 (ATIME): {settings.get('ATIME', 'N/A')} 秒")
        print(f"  滚动速度 (SSPEED): {settings.get('SSPEED', 'N/A')}%")

        print("\n【应用状态】")
        print(f"  时间应用 (TIM): {'启用' if settings.get('TIM', True) else '禁用'}")
        print(f"  日期应用 (DAT): {'启用' if settings.get('DAT', True) else '禁用'}")
        print(f"  温度应用 (TEMP): {'启用' if settings.get('TEMP', True) else '禁用'}")
        print(f"  湿度应用 (HUM): {'启用' if settings.get('HUM', True) else '禁用'}")
        print(f"  电池应用 (BAT): {'启用' if settings.get('BAT', True) else '禁用'}")

        print("\n【显示样式】")
        print(f"  时间模式 (TMODE): {settings.get('TMODE', 'N/A')}")
        print(f"  全局文字颜色 (TCOL): {settings.get('TCOL', 'N/A')}")
        print(f"  大写显示 (UPPERCASE): {settings.get('UPPERCASE', 'N/A')}")

    app_loop = get_app_loop()
    if app_loop:
        print("\n【应用循环】")
        for app in app_loop:
            print(f"  - {app}")

    print("=" * 60)


def preset_simple_time():
    """预设1：简洁时间显示"""
    print("\n📱 应用预设：简洁时间显示")
    print("   只显示时间和日期，禁用其他应用")

    settings = {
        "TIM": True,      # 启用时间
        "DAT": True,      # 启用日期
        "TEMP": False,    # 禁用温度
        "HUM": False,     # 禁用湿度
        "BAT": False,     # 禁用电池
        "TMODE": 1,       # 时间模式：带日历
        "ATIME": 10,      # 每个应用显示10秒
        "ATRANS": True    # 自动切换
    }

    if apply_settings(settings):
        print("✓ 预设应用成功！请重启设备生效")
        return True
    return False


def preset_full_info():
    """预设2：完整信息显示"""
    print("\n📱 应用预设：完整信息显示")
    print("   显示所有内置应用")

    settings = {
        "TIM": True,      # 启用时间
        "DAT": True,      # 启用日期
        "TEMP": True,     # 启用温度
        "HUM": True,      # 启用湿度
        "BAT": True,      # 启用电池
        "TMODE": 1,       # 时间模式
        "ATIME": 5,       # 每个应用显示5秒
        "ATRANS": True    # 自动切换
    }

    if apply_settings(settings):
        print("✓ 预设应用成功！请重启设备生效")
        return True
    return False


def preset_big_clock():
    """预设3：大号时钟"""
    print("\n📱 应用预设：大号时钟")
    print("   使用大字体显示时间")

    settings = {
        "TIM": True,      # 启用时间
        "DAT": False,     # 禁用日期
        "TEMP": False,    # 禁用温度
        "HUM": False,     # 禁用湿度
        "BAT": False,     # 禁用电池
        "TMODE": 5,       # 大号时间模式
        "ATRANS": False   # 不自动切换
    }

    if apply_settings(settings):
        print("✓ 预设应用成功！请重启设备生效")
        return True
    return False


def preset_colorful():
    """预设4：多彩显示"""
    print("\n📱 应用预设：多彩显示")
    print("   使用彩色样式显示信息")

    settings = {
        "TIM": True,
        "DAT": True,
        "TEMP": True,
        "HUM": False,
        "BAT": False,
        "TCOL": "#FFFFFF",      # 白色文字
        "TIME_COL": "#00FF00",  # 绿色时间
        "DATE_COL": "#FFD700",  # 金色日期
        "TEMP_COL": "#FF6347",  # 番茄红温度
        "TMODE": 2,
        "ATIME": 7,
        "ATRANS": True
    }

    if apply_settings(settings):
        print("✓ 预设应用成功！")
        return True
    return False


def custom_brightness():
    """自定义亮度"""
    print("\n💡 设置亮度")
    print("   当前亮度范围: 0-255")
    print("   推荐值: 50-150 (避免过亮导致发热)")

    try:
        choice = input("\n选择模式 [1-自动 / 2-手动]: ").strip()

        if choice == '1':
            settings = {"ABRI": True}
            if apply_settings(settings):
                print("✓ 已启用自动亮度")
        elif choice == '2':
            brightness = input("输入亮度值 (0-255): ").strip()
            try:
                bri = int(brightness)
                if 0 <= bri <= 255:
                    settings = {
                        "ABRI": False,
                        "BRI": bri
                    }
                    if apply_settings(settings):
                        print(f"✓ 亮度已设置为: {bri}")
                else:
                    print("✗ 亮度值必须在 0-255 之间")
            except ValueError:
                print("✗ 请输入有效的数字")
    except KeyboardInterrupt:
        print("\n操作已取消")


def custom_time_mode():
    """自定义时间显示模式"""
    print("\n⏰ 时间显示模式")
    print("=" * 60)
    print("  0 - 时间 + 底部星期条")
    print("  1 - 时间 + 日历 + 底部星期条 (默认)")
    print("  2 - 时间 + 日历 + 顶部星期条")
    print("  3 - 时间 + 日历图标 + 底部星期条")
    print("  4 - 时间 + 日历图标 + 顶部星期条")
    print("  5 - 大号时钟 (可配合 GIF 背景)")
    print("  6 - 二进制时钟")
    print("=" * 60)

    try:
        mode = input("\n选择模式 (0-6): ").strip()
        try:
            tmode = int(mode)
            if 0 <= tmode <= 6:
                settings = {"TMODE": tmode}
                if apply_settings(settings):
                    print(f"✓ 时间模式已设置为: {tmode}")
            else:
                print("✗ 请输入 0-6 之间的数字")
        except ValueError:
            print("✗ 请输入有效的数字")
    except KeyboardInterrupt:
        print("\n操作已取消")


def custom_apps():
    """自定义启用的应用"""
    print("\n📱 自定义应用")
    print("=" * 60)

    current = get_current_settings()
    if not current:
        print("✗ 无法获取当前设置")
        return

    print("\n当前应用状态:")
    apps = {
        "TIM": "时间应用",
        "DAT": "日期应用",
        "TEMP": "温度应用",
        "HUM": "湿度应用",
        "BAT": "电池应用"
    }

    for key, name in apps.items():
        status = "✓ 启用" if current.get(key, True) else "✗ 禁用"
        print(f"  {status} - {name}")

    print("\n" + "=" * 60)
    print("选择要修改的应用:")
    print("  1 - 时间应用")
    print("  2 - 日期应用")
    print("  3 - 温度应用")
    print("  4 - 湿度应用")
    print("  5 - 电池应用")
    print("  0 - 返回")

    try:
        choice = input("\n输入选项: ").strip()

        app_map = {
            "1": "TIM",
            "2": "DAT",
            "3": "TEMP",
            "4": "HUM",
            "5": "BAT"
        }

        if choice in app_map:
            key = app_map[choice]
            toggle = input(f"启用 {apps[key]}? [y/n]: ").strip().lower()

            settings = {key: toggle == 'y'}
            if apply_settings(settings):
                status = "启用" if toggle == 'y' else "禁用"
                print(f"✓ {apps[key]} 已{status}")
                print("⚠️  需要重启设备才能生效")
    except KeyboardInterrupt:
        print("\n操作已取消")


def custom_colors():
    """自定义颜色"""
    print("\n🎨 自定义颜色")
    print("=" * 60)
    print("  1 - 全局文字颜色")
    print("  2 - 时间应用颜色")
    print("  3 - 日期应用颜色")
    print("  4 - 温度应用颜色")
    print("  5 - 预设配色方案")
    print("  0 - 返回")

    try:
        choice = input("\n输入选项: ").strip()

        if choice in ['1', '2', '3', '4']:
            print("\n输入颜色 (格式: #RRGGBB，例如 #FF0000 表示红色)")
            print("常用颜色:")
            print("  #FFFFFF - 白色")
            print("  #FF0000 - 红色")
            print("  #00FF00 - 绿色")
            print("  #0000FF - 蓝色")
            print("  #FFFF00 - 黄色")
            print("  #FF00FF - 紫色")
            print("  #00FFFF - 青色")
            print("  #FFA500 - 橙色")

            color = input("\n颜色: ").strip()

            if not color.startswith('#') or len(color) != 7:
                print("✗ 颜色格式错误")
                return

            color_map = {
                '1': 'TCOL',
                '2': 'TIME_COL',
                '3': 'DATE_COL',
                '4': 'TEMP_COL'
            }

            settings = {color_map[choice]: color}
            if apply_settings(settings):
                print(f"✓ 颜色已设置为: {color}")

        elif choice == '5':
            print("\n预设配色方案:")
            print("  1 - 经典白色")
            print("  2 - 绿色护眼")
            print("  3 - 暖色调")
            print("  4 - 冷色调")
            print("  5 - 彩虹配色")

            preset = input("\n选择方案: ").strip()

            presets = {
                '1': {"TCOL": "#FFFFFF"},
                '2': {"TCOL": "#00FF00", "TIME_COL": "#00FF88", "DATE_COL": "#88FF88"},
                '3': {"TCOL": "#FFD700", "TIME_COL": "#FFA500", "DATE_COL": "#FF8C00"},
                '4': {"TCOL": "#87CEEB", "TIME_COL": "#4169E1", "DATE_COL": "#1E90FF"},
                '5': {"TIME_COL": "#FF0000", "DATE_COL": "#00FF00", "TEMP_COL": "#0000FF"}
            }

            if preset in presets:
                if apply_settings(presets[preset]):
                    print("✓ 配色方案已应用")

    except KeyboardInterrupt:
        print("\n操作已取消")


def custom_timing():
    """自定义时间设置"""
    print("\n⏱️  时间设置")
    print("=" * 60)

    try:
        print("\n1. 每个应用显示时长 (秒)")
        atime = input("   输入时长 (1-60，推荐 5-10): ").strip()

        print("\n2. 滚动速度 (百分比)")
        sspeed = input("   输入速度 (50-200，100=正常): ").strip()

        print("\n3. 自动切换应用")
        atrans = input("   启用自动切换? [y/n]: ").strip().lower()

        settings = {}

        try:
            if atime:
                at = int(atime)
                if 1 <= at <= 60:
                    settings["ATIME"] = at

            if sspeed:
                ss = int(sspeed)
                if 50 <= ss <= 200:
                    settings["SSPEED"] = ss

            if atrans:
                settings["ATRANS"] = atrans == 'y'

            if settings:
                if apply_settings(settings):
                    print("✓ 时间设置已更新")
        except ValueError:
            print("✗ 请输入有效的数字")

    except KeyboardInterrupt:
        print("\n操作已取消")


def reboot_device():
    """重启设备"""
    print("\n🔄 重启设备")
    confirm = input("确认重启 AWTRIX 3? [y/n]: ").strip().lower()

    if confirm == 'y':
        url = f"{AWTRIX_HOST}/api/reboot"
        try:
            response = requests.post(url)
            if response.status_code == 200:
                print("✓ 设备正在重启...")
                print("  请等待约 30-60 秒")
            else:
                print(f"✗ 重启失败: {response.status_code}")
        except Exception as e:
            print(f"✗ 错误: {str(e)}")


def main():
    """主菜单"""
    while True:
        print("\n" + "=" * 60)
        print("🎨 AWTRIX 3 显示设置工具")
        print("=" * 60)
        print("\n【快速预设】")
        print("  1 - 简洁时间显示 (只显示时间和日期)")
        print("  2 - 完整信息显示 (显示所有应用)")
        print("  3 - 大号时钟 (全屏大字体)")
        print("  4 - 多彩显示 (彩色样式)")
        print("\n【自定义设置】")
        print("  5 - 调整亮度")
        print("  6 - 时间显示模式")
        print("  7 - 启用/禁用应用")
        print("  8 - 自定义颜色")
        print("  9 - 时间和速度设置")
        print("\n【其他功能】")
        print("  s - 显示当前设置")
        print("  r - 重启设备")
        print("  0 - 退出")
        print("=" * 60)

        try:
            choice = input("\n请选择: ").strip().lower()

            if choice == '1':
                preset_simple_time()
            elif choice == '2':
                preset_full_info()
            elif choice == '3':
                preset_big_clock()
            elif choice == '4':
                preset_colorful()
            elif choice == '5':
                custom_brightness()
            elif choice == '6':
                custom_time_mode()
            elif choice == '7':
                custom_apps()
            elif choice == '8':
                custom_colors()
            elif choice == '9':
                custom_timing()
            elif choice == 's':
                show_current_settings()
            elif choice == 'r':
                reboot_device()
            elif choice == '0':
                print("\n👋 再见！")
                break
            else:
                print("\n❌ 无效选项")

        except KeyboardInterrupt:
            print("\n\n👋 程序已退出")
            break
        except Exception as e:
            print(f"\n❌ 错误: {str(e)}")


if __name__ == "__main__":
    main()
