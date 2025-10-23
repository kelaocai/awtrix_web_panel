# ⏰ AWTRIX 3 时间设置修复指南

如果你的 AWTRIX 3 显示的时间不正确，通常是因为 NTP 服务器或时区设置有问题。

## 🎯 问题诊断

### 时间差 8 小时
如果 AWTRIX 显示的时间比实际时间早或晚 **8 小时**，说明：
- **时区设置错误**（中国应该是 UTC+8）
- 可能使用了 UTC 时间而非北京时间

### 时间完全错误
如果时间完全不对，说明：
- **NTP 服务器无法访问**
- 网络连接有问题
- NTP 服务器地址配置错误

---

## ✅ 解决方案

### 方法 1：通过 Web 界面配置（推荐）⭐

这是最简单、最直观的方法：

1. **打开 Web 配置界面**
   ```
   在浏览器中访问: http://192.168.2.9
   ```

2. **进入设置页面**
   - 点击页面上的 **Settings** 或 **设置** 按钮
   - 找到 **Time Settings** 或 **时间设置** 选项

3. **配置 NTP 服务器**（选择一个）
   ```
   推荐: ntp.aliyun.com
   备选: ntp.tencent.com
   备选: cn.ntp.org.cn
   ```

4. **配置时区**
   ```
   Timezone: Asia/Shanghai
   或者: CST-8
   或者: UTC+8
   ```

5. **保存并重启**
   - 点击 **Save** 保存设置
   - 点击 **Reboot** 重启设备
   - 等待约 30 秒设备重新启动

---

### 方法 2：使用诊断工具

运行我们提供的诊断脚本：

```bash
python3 fix_time_settings.py
```

这个脚本会：
- ✓ 检查当前设备状态
- ✓ 显示推荐的 NTP 服务器列表
- ✓ 检查 Web 界面是否可访问
- ✓ 发送测试通知验证时间
- ✓ 提供详细的配置指导

---

## 🌐 推荐的中国 NTP 服务器

| NTP 服务器 | 说明 | 推荐度 |
|-----------|------|--------|
| **ntp.aliyun.com** | 阿里云公共 NTP（速度快） | ⭐⭐⭐⭐⭐ |
| **ntp.tencent.com** | 腾讯公共 NTP | ⭐⭐⭐⭐⭐ |
| **cn.ntp.org.cn** | 中国 NTP 快速访问 | ⭐⭐⭐⭐ |
| **ntp1.aliyun.com** | 阿里云 NTP 1 | ⭐⭐⭐⭐ |
| **ntp2.aliyun.com** | 阿里云 NTP 2 | ⭐⭐⭐⭐ |
| **cn.pool.ntp.org** | 中国 NTP 服务器池 | ⭐⭐⭐ |

---

## 🌏 时区配置

中国使用统一的北京时间（CST - China Standard Time）：

| 配置项 | 值 |
|-------|-----|
| 时区名称 | Asia/Shanghai |
| 时区代码 | CST-8 |
| UTC 偏移 | +8 小时 |
| 夏令时 | 无（中国不使用夏令时） |

### 常见时区字符串格式：

```
Asia/Shanghai
CST-8
GMT+8
UTC+8
```

---

## 🔧 通过配置文件设置（高级）

### DoNotTouch.json 配置

AWTRIX 3 的时间配置存储在 `DoNotTouch.json` 文件中。

⚠️ **警告**: 修改此文件需要谨慎，错误的配置可能导致设备无法启动。

**配置示例**:
```json
{
  "ntp_server": "ntp.aliyun.com",
  "timezone": "CST-8",
  "gmt_offset": 28800
}
```

注意：
- `gmt_offset` 以秒为单位，28800 = 8 小时 × 3600 秒
- 修改后需要重启设备

### 如何访问配置文件

1. **通过文件管理器**（如果设备支持）:
   - 访问设备的文件系统
   - 找到 `DoNotTouch.json`
   - 使用文本编辑器修改

2. **通过 FTP/SFTP**（如果启用）:
   - 连接到设备
   - 下载文件
   - 修改后上传

3. **通过串口连接**（需要硬件访问）:
   - 连接 USB 串口
   - 使用串口工具访问文件系统

---

## 🧪 验证时间设置

### 方法 1：观察显示

等待 AWTRIX 3 循环到时间应用，检查显示的时间是否正确。

### 方法 2：发送测试通知

运行以下 Python 代码：

```python
import requests
import datetime

AWTRIX_HOST = "http://192.168.2.9"
current_time = datetime.datetime.now().strftime("%H:%M:%S")

payload = {
    "text": f"当前时间: {current_time}",
    "color": "#00FF00",
    "duration": 10
}

requests.post(f"{AWTRIX_HOST}/api/notify", json=payload)
```

对比通知中显示的时间和 AWTRIX 屏幕上显示的时间是否一致。

### 方法 3：使用诊断脚本

```bash
python3 fix_time_settings.py
```

脚本会自动发送包含当前时间的测试通知。

---

## 🐛 故障排除

### 问题 1: 时间差 8 小时

**原因**: 时区设置为 UTC 而非 CST

**解决方案**:
```
在 Web 界面中设置:
Timezone = Asia/Shanghai 或 CST-8
```

### 问题 2: 时间完全不同步

**原因**: NTP 服务器无法访问

**检查步骤**:
1. 确认设备已连接到互联网
2. Ping NTP 服务器检查网络连通性
3. 更换其他 NTP 服务器

**解决方案**:
```bash
# 在电脑上测试 NTP 服务器
ping ntp.aliyun.com

# 如果无法访问，尝试其他服务器
ping ntp.tencent.com
```

### 问题 3: 设置后仍不生效

**原因**: 未重启设备或配置未保存

**解决方案**:
1. 确认已点击 **Save** 保存设置
2. 重启设备: 访问 `http://192.168.2.9/api/reboot`
3. 等待设备完全重启（约 30-60 秒）

### 问题 4: Web 界面无法访问

**原因**: IP 地址错误或设备离线

**检查步骤**:
```bash
# 1. Ping 设备
ping 192.168.2.9

# 2. 检查设备是否在同一网络
# 3. 确认 IP 地址是否正确
```

---

## 📝 快速配置清单

使用此清单确保所有设置正确：

- [ ] 设备已连接到 WiFi
- [ ] 设备可以访问互联网
- [ ] NTP Server 设置为: `ntp.aliyun.com`
- [ ] Timezone 设置为: `Asia/Shanghai` 或 `CST-8`
- [ ] 已保存设置
- [ ] 已重启设备
- [ ] 等待 2-3 分钟让设备同步时间
- [ ] 验证时间显示正确

---

## 🔗 相关资源

- **AWTRIX 3 官方文档**: https://blueforcer.github.io/awtrix3/
- **AWTRIX 3 GitHub**: https://github.com/blueforcer/awtrix3
- **AWTRIX 3 API 文档**: https://github.com/blueforcer/awtrix3/blob/main/docs/api.md
- **中国 NTP 服务**: http://www.ntp.org.cn/

---

## 💡 提示

1. **首次配置后耐心等待**
   - NTP 同步可能需要 2-3 分钟
   - 不要立即重启设备

2. **网络稳定性**
   - 确保 WiFi 信号良好
   - 避免频繁断网

3. **使用国内 NTP 服务器**
   - 阿里云和腾讯的 NTP 服务器在中国访问速度最快
   - 避免使用国外的 NTP 服务器（可能被墙）

4. **定期检查**
   - 如果时间漂移，可能需要重新同步
   - 通常设备会自动定期同步

---

## 📞 需要帮助？

如果以上方法都无法解决问题：

1. 检查 AWTRIX 3 设备日志
2. 访问 AWTRIX 3 官方论坛或 Discord
3. 在 GitHub 上提交 Issue

---

**最后更新**: 2025-10-23
