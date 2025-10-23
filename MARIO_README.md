# 🎮 超级马里奥动画演示

在 AWTRIX 3 设备上播放超级马里奥主题的动画效果！

## 🎯 脚本说明

### 1. `mario_simple.py` - 简单版本（推荐）

**最简单易用**，不需要额外的图片库，使用文字和表情符号创建动画。

#### 包含的动画：
- 🦘 **马里奥跳跃** - 经典的跳跃动作，带颜色变化
- 💰 **收集金币** - 马里奥移动并收集金币
- 🏃 **马里奥奔跑** - 加速奔跑效果
- ⭐ **获得星星** - 无敌状态动画
- 🎮 **游戏开始** - 经典的倒计时开始画面

#### 运行方式：
```bash
python3 mario_simple.py
```

然后选择你想要播放的动画（1-6）。

---

### 2. `mario_jump_demo.py` - 完整版本（高级）

使用 PIL 库创建真正的 8x8 像素马里奥图标，更加精美。

#### 包含的动画：
- 🦘 **马里奥跳跃动画** - 带真实图标的跳跃
- 🌈 **马里奥彩虹跳跃** - 彩虹效果跳跃
- 📱 **马里奥自定义应用** - 持续显示的应用
- 🍄 **马里奥吃蘑菇** - Power Up 变身效果

#### 运行方式：
```bash
# 需要先安装 Pillow
pip install Pillow

# 运行脚本
python3 mario_jump_demo.py
```

---

## 🚀 快速开始

### 第一次使用：

```bash
# 1. 安装依赖
pip install requests

# 2. 运行简单版（推荐新手）
python3 mario_simple.py

# 选项 1 - 观看马里奥跳跃
```

### 进阶使用：

```bash
# 安装完整依赖（包括图像处理）
pip install -r requirements.txt

# 运行完整版
python3 mario_jump_demo.py
```

---

## 🎨 动画效果预览

### 马里奥跳跃动画

```
准备 →  起跳 →  上升 →  最高点 →  下降 →  着地 →  Yahoo!
  M       M↗      M        M        M      M↘      🌈
```

### 收集金币

```
M → → → 💰 → +100! → Coin!
```

### 获得星星（无敌）

```
M → → ⭐ → ✨M✨ → Invincible! → ⭐STAR⭐
```

---

## 📝 代码示例

### 发送简单的马里奥跳跃

```python
import requests

url = "http://192.168.2.9/api/notify"
payload = {
    "text": "  M↗ ",
    "color": "#FF0000",
    "duration": 2
}
requests.post(url, json=payload)
```

### 创建彩虹效果

```python
payload = {
    "text": "Yahoo!",
    "rainbow": True,
    "duration": 3
}
requests.post(url, json=payload)
```

---

## 🎮 动画序列详解

### 1. 跳跃动画原理

通过快速连续发送不同位置的文字，模拟跳跃动作：

```python
jump_frames = [
    {"text": "  M  ", "color": "#FF0000"},  # 准备
    {"text": "  M↗ ", "color": "#FF4500"},  # 起跳
    {"text": "   M", "color": "#FFD700"},   # 上升
    {"text": "     M", "color": "#00FF00"}, # 最高点
    {"text": "   M", "color": "#FFA500"},   # 下降
    {"text": "  M  ", "color": "#FF0000"},  # 着地
]
```

### 2. 颜色变化

使用不同颜色表示不同状态：
- 🔴 **红色** (#FF0000) - 正常状态
- 🟡 **黄色** (#FFD700) - 上升
- 🟢 **绿色** (#00FF00) - 最高点
- 🟠 **橙色** (#FFA500) - 下降
- 🌈 **彩虹** (rainbow: true) - 庆祝/特殊效果

### 3. 时间控制

```python
time.sleep(0.8)  # 每帧间隔 0.8 秒
```

调整这个值可以控制动画速度：
- 更小 = 更快的动画
- 更大 = 更慢、更流畅的动画

---

## 🛠️ 自定义你的动画

### 修改文字内容

```python
# 将 "Yahoo!" 改成你想要的文字
{"text": "你的文字!", "rainbow": True, "duration": 3}
```

### 修改颜色

```python
# 使用你喜欢的颜色
{"text": "M", "color": "#FF1493"}  # 粉红色马里奥
```

### 调整速度

```python
# 在 mario_simple.py 中找到这一行并修改
time.sleep(0.4)  # 改成 0.2 会更快，改成 0.8 会更慢
```

### 添加新的动画帧

```python
# 在任何动画序列中添加新帧
new_frame = {
    "text": "Super!",
    "color": "#00FF00",
    "duration": 2
}
```

---

## 💡 创意想法

### 1. 马里奥时钟

```python
import datetime

current_time = datetime.datetime.now().strftime("%H:%M")
payload = {
    "text": f"M {current_time}",
    "color": "#FF0000"
}
```

### 2. 马里奥天气

```python
weather = "晴天"
temp = "25°C"
payload = {
    "text": f"M {weather} {temp}",
    "rainbow": True
}
```

### 3. 马里奥通知

```python
def mario_notify(message):
    payload = {
        "text": f"M says: {message}",
        "color": "#FF0000",
        "duration": 5
    }
    requests.post(url, json=payload)
```

---

## 🎵 添加声音（如果设备支持）

```python
payload = {
    "text": "Yahoo!",
    "color": "#FF0000",
    "sound": "mario_jump",  # 需要预先上传音效文件
    "duration": 3
}
```

---

## 🐛 故障排除

### 动画播放太快
```python
# 增加 time.sleep() 的值
time.sleep(1.0)  # 从 0.8 改成 1.0
```

### 动画播放太慢
```python
# 减少 time.sleep() 的值
time.sleep(0.5)  # 从 0.8 改成 0.5
```

### 看不到动画
- 检查 AWTRIX 3 设备是否开机
- 确认 IP 地址是否正确（默认 192.168.2.9）
- 确保设备和电脑在同一网络

### PIL 库安装失败
```bash
# 使用简单版本，不需要 PIL
python3 mario_simple.py
```

---

## 📚 参考资源

- [AWTRIX 3 官方文档](https://blueforcer.github.io/awtrix3/)
- [AWTRIX 3 API 文档](https://github.com/blueforcer/awtrix3/blob/main/docs/api.md)
- [超级马里奥 Wiki](https://www.mariowiki.com/)

---

## 🎮 许可证

本项目仅供学习和娱乐使用。马里奥是任天堂的注册商标。

---

## ❤️ 鸣谢

感谢：
- **AWTRIX 3** 团队提供的优秀硬件和 API
- **任天堂** 创造的经典马里奥角色
- 所有开源贡献者

---

**Let's-a go! 🎮**
