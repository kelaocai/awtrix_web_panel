# AWTRIX 3 配置管理更新说明

## 更新内容

已将所有 Python 脚本中的硬编码 AWTRIX_HOST 地址改为从配置文件读取。

## 新增文件

1. **config.py** - 配置管理模块
2. **config.json.template** - 配置文件模板
3. **config.json** - 实际配置文件（首次运行时自动创建）
4. **CONFIG_README.md** - 配置使用说明
5. **.gitignore** - Git 忽略文件

## 修改的文件

已更新以下文件使用配置模块：

1. `awtrix3_demo.py`
2. `simple_test.py`
3. `mario_simple.py`
4. `fix_time_settings.py`
5. `customize_display.py`
6. `mario_jump_demo.py`

## 使用方法

### 快速开始

1. **首次运行**

   直接运行任何脚本，配置文件会自动创建：
   ```bash
   python3 simple_test.py
   ```

2. **修改配置**

   编辑 `config.json` 文件，更新 AWTRIX 设备地址：
   ```json
   {
     "awtrix_host": "http://192.168.2.9"
   }
   ```

3. **继续使用**

   所有脚本将自动使用新配置，无需修改代码。

### 配置项

| 配置项 | 说明 | 默认值 |
|--------|------|--------|
| `awtrix_host` | AWTRIX 3 设备地址 | `http://192.168.2.9` |

### 多设备管理

如需管理多个设备，可以：

1. 创建多个配置文件（如 `config.home.json`, `config.office.json`）
2. 复制需要的配置文件到 `config.json`
3. 运行脚本

## 优势

✅ **统一管理** - 所有脚本共用一个配置文件
✅ **易于维护** - 更改地址只需修改一处
✅ **安全性** - 配置文件已加入 .gitignore，不会提交个人信息
✅ **自动创建** - 首次运行自动生成默认配置
✅ **向后兼容** - 保持 AWTRIX_HOST 变量名，代码改动最小

## 注意事项

- `config.json` 不会被提交到 Git（已在 .gitignore 中配置）
- `config.json.template` 作为配置示例保留在代码库中
- 如果删除 `config.json`，程序会自动重新创建默认配置

## 故障排查

### 无法连接设备

1. 检查设备是否开机
2. 确认 IP 地址是否正确
3. 确保设备和电脑在同一网络
4. 验证配置文件格式正确

### 测试配置

```bash
# 测试配置模块
python3 config.py

# 测试简单脚本
python3 simple_test.py
```

## 开发者说明

### 在新脚本中使用配置

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import requests
from config import get_awtrix_host

# 获取配置
AWTRIX_HOST = get_awtrix_host()

# 使用配置
url = f"{AWTRIX_HOST}/api/notify"
# ...
```

### 配置模块 API

```python
from config import get_awtrix_host, load_config, save_config

# 获取 AWTRIX 主机地址
host = get_awtrix_host()

# 加载完整配置
config = load_config()

# 保存配置
save_config({"awtrix_host": "http://192.168.1.100"})
```
