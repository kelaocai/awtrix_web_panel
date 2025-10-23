# AWTRIX 3 配置说明

## 配置文件

本项目使用 `config.json` 文件来管理 AWTRIX 3 设备的连接地址等配置信息。

### 配置文件位置

- **配置文件**: `config.json` (实际使用的配置)
- **配置模板**: `config.json.template` (配置示例)

### 首次使用

1. **自动创建配置**

   如果 `config.json` 不存在，程序会在首次运行时自动创建一个默认配置文件。

2. **手动创建配置**

   复制模板文件并修改：
   ```bash
   cp config.json.template config.json
   ```

3. **修改配置**

   编辑 `config.json` 文件，修改 AWTRIX 3 设备的 IP 地址：
   ```json
   {
     "_comment": "AWTRIX 3 Python 脚本配置文件",
     "_note": "复制此文件为 config.json 并修改配置项",
     "awtrix_host": "http://192.168.2.9"
   }
   ```

### 配置项说明

| 配置项 | 说明 | 示例值 |
|--------|------|--------|
| `awtrix_host` | AWTRIX 3 设备的 HTTP 地址 | `"http://192.168.2.9"` |

### 使用方法

所有 Python 脚本都会自动从 `config.json` 读取配置，无需在代码中修改。

#### 示例

```python
from config import get_awtrix_host

# 获取 AWTRIX 主机地址
host = get_awtrix_host()
print(f"AWTRIX Host: {host}")
```

### 注意事项

1. **配置文件优先级**
   - 如果存在 `config.json`，则使用该文件中的配置
   - 如果不存在，则自动创建并使用默认配置

2. **Git 版本控制**
   - `config.json` 应该添加到 `.gitignore` 中，避免提交个人配置
   - `config.json.template` 作为配置示例提交到代码库

3. **多设备管理**

   如果需要管理多个 AWTRIX 3 设备，可以：
   - 创建不同的配置文件（如 `config.home.json`, `config.office.json`）
   - 在运行脚本时临时修改 `config.json`

### 故障排查

#### 连接失败

如果无法连接到 AWTRIX 3 设备，请检查：

1. 设备是否开机
2. IP 地址是否正确
3. 设备和电脑是否在同一网络
4. 配置文件中的地址格式是否正确（包含 `http://`）

#### 测试配置

运行配置模块测试：

```bash
python3 config.py
```

这将显示当前配置的 AWTRIX 主机地址。
