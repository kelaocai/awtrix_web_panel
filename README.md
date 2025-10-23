# AWTRIX 3 发送信息 Demo

这是一个向本地 AWTRIX 3 服务器发送信息的 Python 演示项目。

## 服务器信息

- **AWTRIX 3 地址**: http://192.168.2.9/

## ⚙️ 显示自定义工具

### 🎨 `customize_display.py` - 显示设置工具 ⭐ 新增

完整的交互式显示设置工具，可以自定义 AWTRIX 3 的显示内容。

**功能**:
- 快速预设（简洁时间、完整信息、大号时钟、多彩显示）
- 调整亮度（自动/手动）
- 更改时间显示模式（7 种模式）
- 启用/禁用应用（时间、日期、温度、湿度、电池）
- 自定义颜色（多种预设配色方案）
- 时间和速度设置

**使用方法**:
```bash
python3 customize_display.py
```

**查看你当前的设置**: 参考 `CURRENT_SETTINGS.md`
**详细配置指南**: 参考 `CUSTOMIZE_GUIDE.md`

---

## 文件说明

### 1. `simple_test.py` - 简单测试脚本

最简单的测试脚本，用于快速验证连接是否正常。发送一条彩虹效果的测试消息。

**使用方法**:
```bash
python3 simple_test.py
```

### 2. `awtrix3_demo.py` - 完整演示脚本

包含多种发送信息方式的完整演示，包括:
- 简单文本通知
- 带图标和颜色的通知
- 彩虹效果文本
- 自定义应用
- 指示器设置

**使用方法**:
```bash
python3 awtrix3_demo.py
```

## 依赖安装

```bash
pip install requests
```

## API 使用说明

### 1. 发送通知 ( Notify )

发送一次性通知，显示后自动消失。

**端点**: `POST /api/notify`

**基本示例**:
```python
import requests

url = "http://192.168.2.9/api/notify"
payload = {
    "text": "Hello World",
    "duration": 5  # 显��� 5 秒
}
requests.post(url, json=payload)
```

**带图标和颜色**:
```python
payload = {
    "text": "温度警告",
    "icon": "i005",      # 图标 ID
    "color": "#FF0000",  # 红色文本
    "duration": 10
}
requests.post(url, json=payload)
```

**彩虹效果**:
```python
payload = {
    "text": "Rainbow Text",
    "rainbow": True,
    "duration": 10
}
requests.post(url, json=payload)
```

### 2. 自定义应用 ( Custom App )

创建持续显示的自定义应用，会在应用循环中显示。

**端点**: `POST /api/custom?name=应用名称`

**示例**:
```python
url = "http://192.168.2.9/api/custom"
params = {"name": "myApp"}
payload = {
    "text": "室温 25°C",
    "icon": "i001",
    "color": "#00FF00"
}
requests.post(url, params=params, json=payload)
```

**删除自定义应用**:
```python
# 发送空 payload 即可删除
requests.post(url, params={"name": "myApp"}, json={})
```

### 3. 设置指示器 ( Indicator )

在屏幕右侧显示小型指示器。

**端点**: `POST /api/indicator[1-3]`

- `indicator1`: 右上角
- `indicator2`: 右侧中间
- `indicator3`: 右下角

**示例**:
```python
# 红色闪烁指示器
url = "http://192.168.2.9/api/indicator1"
payload = {
    "color": [255, 0, 0],  # RGB 红色
    "blink": 500           # 500ms 闪烁间隔
}
requests.post(url, json=payload)

# 隐藏指示器
payload = {"color": "0"}  # 或 [0, 0, 0]
requests.post(url, json=payload)
```

## 常用 JSON 参数说明

| 参数 | 类型 | 说明 | 默认值 |
|------|------|------|--------|
| `text` | string | 要显示的文本 | - |
| `icon` | string | 图标 ID (如 "i001") | - |
| `color` | string/array | 文本颜色 (十六进制 "#FF0000" 或 RGB [255,0,0]) | - |
| `rainbow` | boolean | 彩虹效果 (不能与 color 同时使用) | false |
| `duration` | integer | 显示时长(秒) | 5 |
| `background` | string/array | 背景颜色 | - |
| `hold` | boolean | 保持通知直到手动关闭 | false |
| `repeat` | integer | 文本滚动次数 | -1 (无限) |
| `pushIcon` | integer | 图标移动方式 (0/1/2) | 0 |
| `noScroll` | boolean | 禁用文本滚动 | false |
| `scrollSpeed` | integer | 滚动速度百分比 | 100 |

## 进阶用法

### 发送进度条

```python
payload = {
    "text": "下载中",
    "progress": 75,           # 0-100
    "progressC": "#00FF00",   # 进度条颜色
    "progressBC": "#333333"   # 进度条背景色
}
```

### 发送柱状图

```python
payload = {
    "text": "统计",
    "bar": [5, 10, 15, 20, 15, 10, 5],  # 最多 16 个值
    "color": "#FF0000"
}
```

### 发送折线图

```python
payload = {
    "line": [10, 20, 15, 25, 30, 25, 20],
    "color": "#00FF00",
    "autoscale": True  # 自动缩放
}
```

### 带声音的通知

```python
payload = {
    "text": "新消息",
    "sound": "alarm",    # RTTTL 文件名(不含扩展名)
    "loopSound": False   # ��否循环播放
}
```

## 其他 API 端点

### 获取应用列表
```bash
curl http://192.168.2.9/api/loop
```

### 切换应用
```bash
# 下一个应用
curl -X POST http://192.168.2.9/api/nextapp

# 上一个应用
curl -X POST http://192.168.2.9/api/previousapp

# 切换到指定应用
curl -X POST http://192.168.2.9/api/switch \
  -H "Content-Type: application/json" \
  -d '{"name":"Time"}'
```

### 关闭/唤醒通知
```bash
# 关闭通知
curl -X POST http://192.168.2.9/api/notify/dismiss
```

## 图标说明

AWTRIX 3 支持多种图标:
- 使用内置图标 ID: `"i001"`, `"i002"`, `"i003"` 等
- 上传自定义 8x8 像素的图标到设备
- 也可以使用 Base64 编码的 8x8 JPG 图片

## 颜色格式

支持两种颜色格式:
1. **十六进制**: `"#FF0000"` (红色)
2. **RGB 数组**: `[255, 0, 0]` (红色)

## 故障排除

### 1. 连接失败
- 检查 AWTRIX 3 设备是否开机
- 确认 IP 地址 `192.168.1.33` 是否正确
- 确保设备和电脑在同一局域网

### 2. 消息不显示
- 检查 JSON 格式是否正确
- 确认必填参数 (如 `text`) 已提供
- 查看 AWTRIX 3 设备日志

### 3. 图标不显示
- 确认图标 ID 存在
- 检查图标���件是否已上传到设备

## 参考资源

- [AWTRIX 3 官方文档](https://blueforcer.github.io/awtrix3/)
- [AWTRIX 3 GitHub](https://github.com/blueforcer/awtrix3)
- [AWTRIX 3 API 文档](https://github.com/blueforcer/awtrix3/blob/main/docs/api.md)

## 许可证

本示例代码仅供学习和演示使用。
