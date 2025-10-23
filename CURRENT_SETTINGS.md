# 🎨 AWTRIX 3 显示设置 - 快速参考

## 📊 你当前的设置

### 基本设置
- ⚡ **亮度**: 120 (中等亮度)
- 🔆 **自动亮度**: 禁用（手动控制）
- 🔄 **自动切换**: 启用
- ⏱️  **显示时长**: 每个应用 7 秒
- 📜 **滚动速度**: 100% (正常速度)

### 应用状态
- ✅ **时间应用**: 启用
- ❌ **日期应用**: 禁用
- ✅ **温度应用**: 启用
- ✅ **湿度应用**: 启用
- ✅ **电池应用**: 启用

### 显示样式
- 🎨 **时间模式**: TMODE 1 (标准模式，带日历)
- 🌈 **文字颜色**: 白色

---

## 🚀 快速操作指南

### 1. 运行设置工具（推荐）

```bash
python3 customize_display.py
```

进入交互式菜单，可以方便地调整所有设置。

---

## 💡 常用场景配置

### 场景 1：只显示时间 ⏰

如果你只想显示时间，禁用其他应用：

```bash
python3 customize_display.py
# 选择 1 - 简洁时间显示
```

或者使用 API：

```python
import requests

url = "http://192.168.2.9/api/settings"
settings = {
    "TIM": True,      # 只保留时间
    "DAT": False,     # 禁用日期
    "TEMP": False,    # 禁用温度
    "HUM": False,     # 禁用湿度
    "BAT": False      # 禁用电池
}
requests.post(url, json=settings)

# 然后重启设备
requests.post("http://192.168.2.9/api/reboot")
```

---

### 场景 2：大号时钟（远距离观看）🔍

切换到大字体模式：

```bash
python3 customize_display.py
# 选择 3 - 大号时钟
```

或者：

```python
import requests

url = "http://192.168.2.9/api/settings"
settings = {
    "TMODE": 5,       # 大号时钟模式
    "TIM": True,      # 启用时间
    "DAT": False,     # 禁用日期
    "TEMP": False,
    "HUM": False,
    "BAT": False,
    "ATRANS": False   # 不自动切换
}
requests.post(url, json=settings)
```

---

### 场景 3：调整亮度 💡

#### 启用自动亮度（推荐）

```python
import requests

url = "http://192.168.2.9/api/settings"
settings = {"ABRI": True}
requests.post(url, json=settings)
```

#### 设置固定亮度

白天使用高亮度：
```python
settings = {
    "ABRI": False,
    "BRI": 180  # 高亮度（白天）
}
requests.post(url, json=settings)
```

夜间使用低亮度：
```python
settings = {
    "ABRI": False,
    "BRI": 30  # 低亮度（夜间）
}
requests.post(url, json=settings)
```

---

### 场景 4：彩色显示 🌈

添加彩色效果：

```python
import requests

url = "http://192.168.2.9/api/settings"
settings = {
    "TIME_COL": "#00FF00",  # 绿色时间
    "DATE_COL": "#FFD700",  # 金色日期
    "TEMP_COL": "#FF6347",  # 番茄红温度
    "HUM_COL": "#1E90FF"    # 道奇蓝湿度
}
requests.post(url, json=settings)
```

---

### 场景 5：恢复日期显示 📅

你的日期应用当前被禁用了，如果想重新启用：

```python
import requests

url = "http://192.168.2.9/api/settings"
settings = {"DAT": True}
requests.post(url, json=settings)

# 重启设备使更改生效
requests.post("http://192.168.2.9/api/reboot")
```

---

## 🎯 时间显示模式参考

你当前使用的是 **TMODE 1**（标准模式），其他可选模式：

```
TMODE 0 - 简约模式（时间 + 底部星期）
TMODE 1 - 标准模式（时间 + 日历 + 底部星期）✅ 当前
TMODE 2 - 标准模式（时间 + 日历 + 顶部星期）
TMODE 3 - 日历图标模式（底部星期）
TMODE 4 - 日历图标模式（顶部星期）
TMODE 5 - 大号时钟 ⭐ 推荐
TMODE 6 - 二进制时钟 🤓
```

切换模式：

```python
import requests

url = "http://192.168.2.9/api/settings"
settings = {"TMODE": 5}  # 改为大号时钟
requests.post(url, json=settings)
```

---

## 🎨 常用颜色代码

| 颜色 | 代码 | 适用场景 |
|-----|------|---------|
| 白色 | #FFFFFF | 默认，清晰 |
| 绿色 | #00FF00 | 护眼，夜间 |
| 红色 | #FF0000 | 警告，温度 |
| 蓝色 | #0000FF | 冷色，湿度 |
| 黄色 | #FFFF00 | 醒目，提醒 |
| 橙色 | #FFA500 | 温暖 |
| 金色 | #FFD700 | 高级感 |
| 青色 | #00FFFF | 清新 |

---

## 🔧 一键命令

### 重启设备

```bash
curl -X POST http://192.168.2.9/api/reboot
```

### 查看当前设置

```bash
curl http://192.168.2.9/api/settings | python3 -m json.tool
```

### 恢复默认设置

```bash
curl -X POST http://192.168.2.9/api/resetSettings
```

---

## 📝 推荐的显示配置

根据你当前的设置，这里有一些建议：

### 建议 1：恢复日期显示 ⭐

你的日期应用被禁用了，建议启用以获得完整的时间信息：

```bash
python3 -c "
import requests
url = 'http://192.168.2.9/api/settings'
requests.post(url, json={'DAT': True})
print('✓ 已启用日期应用，请重启设备')
"
```

### 建议 2：启用自动亮度 💡

当前使用固定亮度 120，建议启用自动亮度以适应环境光线：

```bash
python3 -c "
import requests
url = 'http://192.168.2.9/api/settings'
requests.post(url, json={'ABRI': True})
print('✓ 已启用自动亮度')
"
```

### 建议 3：添加彩色效果 🌈

当前使用白色文字，可以尝试彩色配置：

```bash
python3 customize_display.py
# 选择 4 - 多彩显示
```

---

## 🎮 启动设置工具

最简单的方式是运行交互式设置工具：

```bash
cd /Users/kelaocai/code/AWTRIX3
python3 customize_display.py
```

菜单选项：
- `1-4` - 快速预设（一键应用）
- `5` - 调整亮度
- `6` - 更改时间显示模式
- `7` - 启用/禁用应用
- `8` - 自定义颜色
- `9` - 时间和速度设置
- `s` - 显示当前设置
- `r` - 重启设备

---

## 📚 更多信息

- 详细配置指南: `CUSTOMIZE_GUIDE.md`
- API 文档: https://github.com/blueforcer/awtrix3/blob/main/docs/api.md

---

**设备地址**: http://192.168.2.9
**最后更新**: 2025-10-23
