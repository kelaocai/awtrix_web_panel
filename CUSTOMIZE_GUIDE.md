# 🎨 AWTRIX 3 显示自定义指南

完整的 AWTRIX 3 显示设置和自定义教程

---

## 🚀 快速开始

运行显示设置工具：

```bash
python3 customize_display.py
```

---

## 📋 目录

1. [快速预设](#快速预设)
2. [自定义应用](#自定义应用)
3. [时间显示模式](#时间显示模式)
4. [颜色设置](#颜色设置)
5. [亮度调整](#亮度调整)
6. [时间和速度](#时间和速度)
7. [高级设置](#高级设置)

---

## 🎯 快速预设

### 预设 1：简洁时间显示 ⭐ 推荐

**效果**：只显示时间和日期，界面简洁清爽

**适合**：想要简单时钟的用户

**配置**：
```python
{
    "TIM": True,      # 启用时间
    "DAT": True,      # 启用日期
    "TEMP": False,    # 禁用温度
    "HUM": False,     # 禁用湿度
    "BAT": False,     # 禁用电池
    "TMODE": 1,       # 带日历的时间模式
    "ATIME": 10       # 每个应用显示 10 秒
}
```

### 预设 2：完整信息显示

**效果**：显示所有内置应用（时间、日期、温度、湿度、电池）

**适合**：想要完整监控信息的用户

**配置**：
```python
{
    "TIM": True,
    "DAT": True,
    "TEMP": True,
    "HUM": True,
    "BAT": True,
    "ATIME": 5        # 每个应用显示 5 秒
}
```

### 预设 3：大号时钟

**效果**：全屏大字体显示时间

**适合**：远距离观看

**配置**：
```python
{
    "TIM": True,
    "TMODE": 5,       # 大号时钟模式
    "ATRANS": False   # 不自动切换
}
```

### 预设 4：多彩显示

**效果**：使用彩色样式显示各种信息

**适合**：喜欢色彩丰富的用户

**配置**：
```python
{
    "TIME_COL": "#00FF00",  # 绿色时间
    "DATE_COL": "#FFD700",  # 金色日期
    "TEMP_COL": "#FF6347"   # 番茄红温度
}
```

---

## 📱 自定义应用

### 内置应用列表

AWTRIX 3 有 5 个内置应用：

| 应用 | 代码 | 说明 | 默认状态 |
|-----|------|------|---------|
| ⏰ 时间 | TIM | 显示当前时间 | 启用 |
| 📅 日期 | DAT | 显示当前日期 | 启用 |
| 🌡️ 温度 | TEMP | 显示温度（需要传感器） | 启用 |
| 💧 湿度 | HUM | 显示湿度（需要传感器） | 启用 |
| 🔋 电池 | BAT | 显示电池电量 | 启用 |

### 启用/禁用应用

#### 方法 1：使用设置工具

```bash
python3 customize_display.py
# 选择选项 7
```

#### 方法 2：使用 API

```python
import requests

url = "http://192.168.2.9/api/settings"

# 禁用温度和湿度应用
settings = {
    "TEMP": False,
    "HUM": False
}

requests.post(url, json=settings)
```

#### 方法 3：使用 curl

```bash
# 禁用电池应用
curl -X POST http://192.168.2.9/api/settings \
  -H "Content-Type: application/json" \
  -d '{"BAT": false}'
```

⚠️ **重要**：修改应用启用状态后，需要**重启设备**才能生效！

---

## ⏰ 时间显示模式

AWTRIX 3 提供 7 种时间显示模式（TMODE 0-6）：

### TMODE 0 - 简约模式
```
┌──────────┐
│  12:34   │  ← 时间
│ M T W T F│  ← 星期条（底部）
└──────────┘
```

### TMODE 1 - 标准模式（默认）⭐
```
┌──────────┐
│ [15] 12:34│ ← 日历 + 时间
│ M T W T F │ ← 星期条（底部）
└──────────┘
```

### TMODE 2 - 标准模式（顶部星期）
```
┌──────────┐
│ M T W T F │ ← 星期条（顶部）
│ [15] 12:34│ ← 日历 + 时间
└──────────┘
```

### TMODE 3 - 日历图标模式
```
┌──────────┐
│ 📅  12:34 │ ← 日历图标 + 时间
│ M T W T F │ ← 星期条（底部）
└──────────┘
```

### TMODE 4 - 日历图标模式（顶部星期）
```
┌──────────┐
│ M T W T F │ ← 星期条（顶部）
│ 📅  12:34 │ ← 日历图标 + 时间
└──────────┘
```

### TMODE 5 - 大号时钟 ⭐ 推荐（远距离观看）
```
┌──────────┐
│          │
│  12:34   │ ← 大字体时间
│          │
└──────────┘
```
💡 可以配合 `bigtime.gif` 作为背景动画

### TMODE 6 - 二进制时钟 🤓
```
┌──────────┐
│ ●●●●●○○○ │ ← 小时（二进制）
│ ○○●●●●○○ │ ← 分钟（二进制）
│ ●○●○●●●● │ ← 秒（二进制）
└──────────┘
```

### 设置时间模式

```python
import requests

url = "http://192.168.2.9/api/settings"

# 设置为大号时钟
settings = {"TMODE": 5}

requests.post(url, json=settings)
```

---

## 🎨 颜色设置

### 可配置的颜色

| 设置项 | 代码 | 说明 |
|--------|------|------|
| 全局文字颜色 | TCOL | 所有文字的默认颜色 |
| 时间应用颜色 | TIME_COL | 时间显示的颜色 |
| 日期应用颜色 | DATE_COL | 日期显示的颜色 |
| 温度应用颜色 | TEMP_COL | 温度显示的颜色 |
| 湿度应用颜色 | HUM_COL | 湿度显示的颜色 |
| 电池应用颜色 | BAT_COL | 电池显示的颜色 |
| 日历标题颜色 | CHCOL | 日历头部颜色 |
| 日历背景颜色 | CBCOL | 日历背景颜色 |
| 星期激活颜色 | WDCA | 当前星期的颜色 |
| 星期非激活颜色 | WDCI | 其他星期的颜色 |

### 常用颜色参考

| 颜色 | 十六进制 | RGB | 效果 |
|-----|---------|-----|-----|
| 白色 | #FFFFFF | [255,255,255] | ⚪ 明亮清晰 |
| 红色 | #FF0000 | [255,0,0] | 🔴 警告/重要 |
| 绿色 | #00FF00 | [0,255,0] | 🟢 护眼/正常 |
| 蓝色 | #0000FF | [0,0,255] | 🔵 冷色调 |
| 黄色 | #FFFF00 | [255,255,0] | 🟡 温暖明亮 |
| 橙色 | #FFA500 | [255,165,0] | 🟠 温暖 |
| 紫色 | #FF00FF | [255,0,255] | 🟣 个性 |
| 青色 | #00FFFF | [0,255,255] | 🔷 清新 |
| 金色 | #FFD700 | [255,215,0] | ⭐ 高贵 |
| 粉色 | #FF69B4 | [255,105,180] | 💗 柔和 |

### 预设配色方案

#### 方案 1：经典白色
```python
{
    "TCOL": "#FFFFFF"
}
```

#### 方案 2：绿色护眼 ⭐ 推荐（夜间）
```python
{
    "TCOL": "#00FF00",
    "TIME_COL": "#00FF88",
    "DATE_COL": "#88FF88"
}
```

#### 方案 3：暖色调
```python
{
    "TCOL": "#FFD700",      # 金色
    "TIME_COL": "#FFA500",  # 橙色
    "DATE_COL": "#FF8C00"   # 深橙
}
```

#### 方案 4：冷色调
```python
{
    "TCOL": "#87CEEB",      # 天蓝
    "TIME_COL": "#4169E1",  # 皇家蓝
    "DATE_COL": "#1E90FF"   # 道奇蓝
}
```

#### 方案 5：彩虹配色 🌈
```python
{
    "TIME_COL": "#FF0000",  # 红
    "DATE_COL": "#00FF00",  # 绿
    "TEMP_COL": "#0000FF"   # 蓝
}
```

### 设置颜色

```python
import requests

url = "http://192.168.2.9/api/settings"

# 设置绿色护眼配色
settings = {
    "TCOL": "#00FF00",
    "TIME_COL": "#00FF88",
    "DATE_COL": "#88FF88"
}

requests.post(url, json=settings)
```

---

## 💡 亮度调整

### 亮度范围

- **最小值**: 0（关闭）
- **最大值**: 255（最亮）
- **推荐值**: 50-150（避免过热）

### 自动亮度 ⭐ 推荐

使用光线传感器自动调整亮度：

```python
import requests

url = "http://192.168.2.9/api/settings"

# 启用自动亮度
settings = {"ABRI": True}

requests.post(url, json=settings)
```

### 手动亮度

```python
# 设置固定亮度
settings = {
    "ABRI": False,  # 关闭自动亮度
    "BRI": 100      # 设置亮度为 100
}

requests.post(url, json=settings)
```

### 不同场景的推荐亮度

| 场景 | 推荐亮度 | 说明 |
|------|---------|------|
| 白天 | 150-200 | 环境光充足 |
| 傍晚 | 80-120 | 光线适中 |
| 夜晚 | 30-60 | 避免刺眼 |
| 睡眠 | 10-20 | 最低亮度 |

---

## ⏱️ 时间和速度

### 应用显示时长（ATIME）

每个应用在屏幕上显示的时间（秒）

```python
# 设置每个应用显示 8 秒
settings = {"ATIME": 8}
```

**推荐值**：
- 快速浏览：3-5 秒
- 正常：5-10 秒
- 慢速：10-15 秒

### 滚动速度（SSPEED）

文字滚动的速度（百分比）

```python
# 设置滚动速度为正常速度的 80%（更慢）
settings = {"SSPEED": 80}

# 设置滚动速度为正常速度的 150%（更快）
settings = {"SSPEED": 150}
```

**推荐值**：
- 慢速滚动：60-80%
- 正常速度：100%
- 快速滚动：120-150%

### 自动切换（ATRANS）

是否自动切换到下一个应用

```python
# 启用自动切换
settings = {"ATRANS": True}

# 禁用自动切换（需手动切换）
settings = {"ATRANS": False}
```

### 切换效果（TEFF）

应用之间的过渡效果（0-10）

```python
# 设置过渡效果为 5
settings = {"TEFF": 5}
```

### 切换速度（TSPEED）

过渡动画的速度（毫秒）

```python
# 设置过渡速度为 800ms（较慢）
settings = {"TSPEED": 800}

# 设置过渡速度为 300ms（较快）
settings = {"TSPEED": 300}
```

---

## 🔧 高级设置

### 大写显示

强制所有文字显示为大写：

```python
settings = {"UPPERCASE": True}
```

### 全局特效覆盖

在所有应用上添加特效：

```python
# 添加下雨效果
settings = {"OVERLAY": "rain"}

# 可用效果：
# - "clear"   - 无效果
# - "snow"    - 下雪
# - "rain"    - 下雨
# - "drizzle" - 小雨
# - "storm"   - 暴风雨
# - "thunder" - 雷电
# - "frost"   - 霜冻
```

### 星期起始日

设置一周从周一还是周日开始：

```python
# 从周一开始
settings = {"SOM": True}

# 从周日开始
settings = {"SOM": False}
```

### 温度单位

```python
# 摄氏度
settings = {"CEL": True}

# 华氏度
settings = {"CEL": False}
```

---

## 📝 完整配置示例

### 示例 1：办公桌显示

```python
import requests

url = "http://192.168.2.9/api/settings"

settings = {
    # 应用设置
    "TIM": True,
    "DAT": True,
    "TEMP": True,
    "HUM": False,
    "BAT": False,

    # 显示样式
    "TMODE": 1,
    "TCOL": "#FFFFFF",
    "TIME_COL": "#00FF00",
    "DATE_COL": "#FFD700",

    # 时间设置
    "ATIME": 7,
    "SSPEED": 100,
    "ATRANS": True,

    # 亮度
    "ABRI": True
}

requests.post(url, json=settings)
```

### 示例 2：卧室夜灯

```python
settings = {
    # 只显示时间
    "TIM": True,
    "DAT": False,
    "TEMP": False,
    "HUM": False,
    "BAT": False,

    # 大号时钟
    "TMODE": 5,

    # 暗淡的绿色
    "TCOL": "#003300",

    # 低亮度
    "ABRI": False,
    "BRI": 20,

    # 不自动切换
    "ATRANS": False
}

requests.post(url, json=settings)
```

### 示例 3：信息中心

```python
settings = {
    # 显示所有信息
    "TIM": True,
    "DAT": True,
    "TEMP": True,
    "HUM": True,
    "BAT": True,

    # 标准模式
    "TMODE": 1,

    # 彩色显示
    "TIME_COL": "#00FF00",
    "DATE_COL": "#FFD700",
    "TEMP_COL": "#FF6347",
    "HUM_COL": "#1E90FF",
    "BAT_COL": "#32CD32",

    # 快速切换
    "ATIME": 4,
    "SSPEED": 120,
    "ATRANS": True,

    # 中等亮度
    "ABRI": False,
    "BRI": 120
}

requests.post(url, json=settings)
```

---

## 🛠️ 常用操作

### 查看当前设置

```bash
curl http://192.168.2.9/api/settings
```

### 重启设备

```bash
curl -X POST http://192.168.2.9/api/reboot
```

### 恢复默认设置

```bash
curl -X POST http://192.168.2.9/api/resetSettings
```

---

## 💡 优化建议

### 1. 亮度设置
- ✅ 使用自动亮度功能
- ✅ 避免长时间最大亮度（防止过热）
- ✅ 夜间使用低亮度保护眼睛

### 2. 应用选择
- ✅ 禁用不需要的应用减少干扰
- ✅ 根据实际需求选择显示内容
- ✅ 传感器未连接时禁用温湿度应用

### 3. 颜色搭配
- ✅ 使用对比度高的颜色提高可读性
- ✅ 避免使用过于鲜艳的颜色（容易疲劳）
- ✅ 夜间使用绿色或暖色调

### 4. 时间设置
- ✅ 信息较多时适当延长显示时间
- ✅ 根据阅读速度调整滚动速度
- ✅ 重要信息可以禁用自动切换

---

## 🔗 相关链接

- **AWTRIX 3 官方文档**: https://blueforcer.github.io/awtrix3/
- **API 文档**: https://github.com/blueforcer/awtrix3/blob/main/docs/api.md
- **效果展示**: https://blueforcer.github.io/awtrix3/#/effects

---

**最后更新**: 2025-10-23
