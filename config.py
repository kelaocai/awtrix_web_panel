"""
AWTRIX 3 配置管理模块
从本地配置文件读取配置项
"""

import json
import os
from pathlib import Path

# 配置文件路径
CONFIG_FILE = "config.json"
CONFIG_TEMPLATE = "config.json.template"

# 默认配置
DEFAULT_CONFIG = {
    "awtrix_host": "http://192.168.2.9",
    "_comment": "AWTRIX 3 配置文件",
    "_note": "如果 config.json 不存在，会自动创建并使用默认配置"
}


def load_config():
    """
    加载配置文件
    如果配置文件不存在，则创建一个使用默认值的配置文件

    Returns:
        dict: 配置字典
    """
    config_path = Path(CONFIG_FILE)

    # 如果配置文件不存在，创建默认配置文件
    if not config_path.exists():
        print(f"⚠️  配置文件 {CONFIG_FILE} 不存在，正在创建默认配置...")
        save_config(DEFAULT_CONFIG)
        print(f"✓ 已创建配置文件: {CONFIG_FILE}")
        print(f"  请根据需要修改配置文件中的 awtrix_host 地址")
        return DEFAULT_CONFIG.copy()

    # 读取配置文件
    try:
        with open(config_path, 'r', encoding='utf-8') as f:
            config = json.load(f)
        return config
    except Exception as e:
        print(f"❌ 读取配置文件失败: {e}")
        print(f"   使用默认配置")
        return DEFAULT_CONFIG.copy()


def save_config(config):
    """
    保存配置到文件

    Args:
        config (dict): 配置字典
    """
    try:
        with open(CONFIG_FILE, 'w', encoding='utf-8') as f:
            json.dump(config, f, indent=2, ensure_ascii=False)
    except Exception as e:
        print(f"❌ 保存配置文件失败: {e}")


def get_awtrix_host():
    """
    获取 AWTRIX 主机地址

    Returns:
        str: AWTRIX 主机地址
    """
    config = load_config()
    return config.get('awtrix_host', DEFAULT_CONFIG['awtrix_host'])


# 为了向后兼容，可以直接导入 AWTRIX_HOST
AWTRIX_HOST = get_awtrix_host()


if __name__ == "__main__":
    # 测试配置读取
    print("当前配置:")
    print(f"AWTRIX_HOST: {get_awtrix_host()}")
