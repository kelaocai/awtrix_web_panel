# 阿里云 ECS 端口放行完整指南

本文档详细说明如何在阿里云 ECS 服务器上配置安全组规则，实现端口放行。

## 目录
- [安全组基础概念](#安全组基础概念)
- [配置前的准备](#配置前的准备)
- [通过控制台配置端口放行](#通过控制台配置端口放行)
- [通过命令行配置端口放行](#通过命令行配置端口放行)
- [常用端口配置示例](#常用端口配置示例)
- [安全最佳实践](#安全最佳实践)
- [故障排查](#故障排查)

---

## 安全组基础概念

### 什么是安全组？
安全组是一种虚拟防火墙，用于控制 ECS 实例的入站和出站流量。安全组通过安全组规则来实现访问控制。

### 核心概念
- **入方向规则**：控制从外部到 ECS 实例的流量（入站流量）
- **出方向规则**：控制从 ECS 实例到外部的流量（出站流量）
- **授权策略**：允许（Allow）或拒绝（Deny）流量
- **优先级**：1-100，数字越小优先级越高
- **授权对象**：允许访问的 IP 地址或地址段

### 安全组默认行为
- **默认拒绝所有入站流量**（白名单模式）
- **默认允许所有出站流量**
- 需要显式添加规则来放行特定端口

---

## 配置前的准备

### 1. 确定需要开放的端口
根据应用需求确定需要开放的端口号，常见端口包括：

| 服务类型 | 默认端口 | 协议 | 说明 |
|---------|---------|------|------|
| HTTP | 80 | TCP | Web 服务（非加密） |
| HTTPS | 443 | TCP | Web 服务（SSL/TLS 加密） |
| SSH | 22 | TCP | 远程登录 |
| FTP | 21 | TCP | 文件传输 |
| MySQL | 3306 | TCP | MySQL 数据库 |
| Redis | 6379 | TCP | Redis 数据库 |
| MongoDB | 27017 | TCP | MongoDB 数据库 |
| MQTT | 1883 | TCP | MQTT 协议（非加密） |
| MQTT SSL | 8883 | TCP | MQTT 协议（SSL 加密） |
| WebSocket | 8888 | TCP | WebSocket 连接 |
| 自定义端口 | 任意 | TCP/UDP | 根据应用需求 |

### 2. 确定授权对象
根据安全需求选择合适的授权对象：
- **0.0.0.0/0**：允许所有 IP 访问（公网服务，安全性最低）
- **特定 IP**：例如 `39.108.65.25/32`（仅允许指定 IP）
- **IP 地址段**：例如 `192.168.1.0/24`（允许整个子网）
- **安全组 ID**：允许其他安全组内的实例访问

---

## 通过控制台配置端口放行

### 方法一：快速配置（推荐新手）

#### 步骤 1：登录阿里云控制台
1. 访问 https://ecs.console.aliyun.com/
2. 登录您的阿里云账号

#### 步骤 2：进入安全组管理
1. 在左侧导航栏，选择 **网络与安全** > **安全组**
2. 在顶部选择实例所在的**地域**（例如：华北 2 (北京)、华东 1 (杭州)）
3. 找到您的 ECS 实例关联的安全组

💡 **提示**：如果不知道实例关联的安全组：
   - 进入 **实例与镜像** > **实例**
   - 点击实例 ID 进入详情页
   - 在 **安全组** 标签页查看关联的安全组

#### 步骤 3：添加安全组规则
1. 点击安全组 ID 或右侧的 **配置规则**
2. 选择 **入方向** 标签页（配置入站流量）
3. 点击 **手动添加** 或 **快速添加**

#### 步骤 4：配置规则参数

**使用"快速添加"（常用端口）**：
- 勾选常用端口，如：HTTP(80)、HTTPS(443)、SSH(22) 等
- 授权对象：选择 `0.0.0.0/0`（允许所有 IP）或输入特定 IP
- 点击 **确定**

**使用"手动添加"（自定义端口）**：
配置以下参数：

| 参数 | 说明 | 示例值 |
|-----|------|--------|
| **授权策略** | 允许或拒绝 | 允许 |
| **优先级** | 1-100，数字越小优先级越高 | 1 |
| **协议类型** | TCP、UDP、ICMP、GRE 等 | TCP |
| **端口范围** | 单个端口或范围 | `1883/1883`（单个端口）<br>`8000/9000`（端口范围）<br>`80/80,443/443`（多个端口） |
| **授权对象** | 允许访问的 IP 地址 | `0.0.0.0/0`（所有 IP）<br>`192.168.1.100/32`（单个 IP）<br>`10.0.0.0/8`（内网段） |
| **描述** | 规则说明（可选） | "开放 MQTT 端口" |

#### 步骤 5：保存并验证
1. 点击 **保存**
2. 规则立即生效，无需重启实例
3. 使用 `telnet` 或端口扫描工具验证端口是否开放

---

### 方法二：通过实例安全组配置

#### 步骤 1：从实例入口配置
1. 进入 **实例与镜像** > **实例**
2. 找到目标实例，点击 **更多** > **网络和安全组** > **安全组配置**
3. 点击 **配置规则**

#### 步骤 2：添加规则
按照"方法一 - 步骤 4"的参数说明配置规则

---

## 通过命令行配置端口放行

### 使用阿里云 CLI

#### 1. 安装阿里云 CLI
```bash
# Ubuntu/Debian
wget https://aliyuncli.alicdn.com/aliyun-cli-linux-latest-amd64.tgz
tar -xzf aliyun-cli-linux-latest-amd64.tgz
sudo mv aliyun /usr/local/bin/

# 配置凭证
aliyun configure
```

#### 2. 查询安全组 ID
```bash
# 查询指定地域的安全组列表
aliyun ecs DescribeSecurityGroups --RegionId cn-beijing

# 查询实例关联的安全组
aliyun ecs DescribeInstances --InstanceIds '["i-bp1xxxxx"]' --RegionId cn-beijing
```

#### 3. 添加安全组规则（入方向）
```bash
# 开放单个 TCP 端口（例如 1883）
aliyun ecs AuthorizeSecurityGroup \
  --RegionId cn-beijing \
  --SecurityGroupId sg-bp1xxxxx \
  --IpProtocol tcp \
  --PortRange 1883/1883 \
  --SourceCidrIp 0.0.0.0/0 \
  --Priority 1 \
  --Policy accept \
  --Description "开放MQTT端口"

# 开放端口范围（例如 8000-9000）
aliyun ecs AuthorizeSecurityGroup \
  --RegionId cn-beijing \
  --SecurityGroupId sg-bp1xxxxx \
  --IpProtocol tcp \
  --PortRange 8000/9000 \
  --SourceCidrIp 0.0.0.0/0 \
  --Priority 1

# 开放 UDP 端口
aliyun ecs AuthorizeSecurityGroup \
  --RegionId cn-beijing \
  --SecurityGroupId sg-bp1xxxxx \
  --IpProtocol udp \
  --PortRange 53/53 \
  --SourceCidrIp 0.0.0.0/0 \
  --Priority 1
```

#### 4. 查询已有规则
```bash
# 查询入方向规则
aliyun ecs DescribeSecurityGroupAttribute \
  --SecurityGroupId sg-bp1xxxxx \
  --RegionId cn-beijing \
  --Direction ingress

# 查询出方向规则
aliyun ecs DescribeSecurityGroupAttribute \
  --SecurityGroupId sg-bp1xxxxx \
  --RegionId cn-beijing \
  --Direction egress
```

#### 5. 删除安全组规则
```bash
# 删除指定规则
aliyun ecs RevokeSecurityGroup \
  --RegionId cn-beijing \
  --SecurityGroupId sg-bp1xxxxx \
  --IpProtocol tcp \
  --PortRange 1883/1883 \
  --SourceCidrIp 0.0.0.0/0 \
  --Priority 1
```

---

## 常用端口配置示例

### 示例 1：Web 服务器（HTTP + HTTPS）

#### 控制台配置
| 协议 | 端口范围 | 授权对象 | 描述 |
|------|---------|---------|------|
| TCP | 80/80 | 0.0.0.0/0 | HTTP |
| TCP | 443/443 | 0.0.0.0/0 | HTTPS |

#### CLI 命令
```bash
# 开放 HTTP
aliyun ecs AuthorizeSecurityGroup \
  --RegionId cn-beijing \
  --SecurityGroupId sg-bp1xxxxx \
  --IpProtocol tcp \
  --PortRange 80/80 \
  --SourceCidrIp 0.0.0.0/0 \
  --Priority 1 \
  --Description "HTTP"

# 开放 HTTPS
aliyun ecs AuthorizeSecurityGroup \
  --RegionId cn-beijing \
  --SecurityGroupId sg-bp1xxxxx \
  --IpProtocol tcp \
  --PortRange 443/443 \
  --SourceCidrIp 0.0.0.0/0 \
  --Priority 1 \
  --Description "HTTPS"
```

---

### 示例 2：MQTT 服务器（非加密 + SSL）

#### 控制台配置
| 协议 | 端口范围 | 授权对象 | 描述 |
|------|---------|---------|------|
| TCP | 1883/1883 | 0.0.0.0/0 | MQTT |
| TCP | 8883/8883 | 0.0.0.0/0 | MQTT SSL |

#### CLI 命令
```bash
# 开放 MQTT 非加密端口
aliyun ecs AuthorizeSecurityGroup \
  --RegionId cn-beijing \
  --SecurityGroupId sg-bp1xxxxx \
  --IpProtocol tcp \
  --PortRange 1883/1883 \
  --SourceCidrIp 0.0.0.0/0 \
  --Priority 1 \
  --Description "MQTT"

# 开放 MQTT SSL 端口
aliyun ecs AuthorizeSecurityGroup \
  --RegionId cn-beijing \
  --SecurityGroupId sg-bp1xxxxx \
  --IpProtocol tcp \
  --PortRange 8883/8883 \
  --SourceCidrIp 0.0.0.0/0 \
  --Priority 1 \
  --Description "MQTT-SSL"
```

---

### 示例 3：SSH 限制特定 IP 访问（安全）

#### 控制台配置
| 协议 | 端口范围 | 授权对象 | 描述 |
|------|---------|---------|------|
| TCP | 22/22 | 1.2.3.4/32 | SSH（仅允许特定 IP） |

#### CLI 命令
```bash
# 限制 SSH 访问源 IP
aliyun ecs AuthorizeSecurityGroup \
  --RegionId cn-beijing \
  --SecurityGroupId sg-bp1xxxxx \
  --IpProtocol tcp \
  --PortRange 22/22 \
  --SourceCidrIp 1.2.3.4/32 \
  --Priority 1 \
  --Description "SSH-限制IP"
```

💡 **安全提示**：强烈建议为 SSH 端口配置特定 IP 白名单，而不是开放给所有 IP（0.0.0.0/0）

---

### 示例 4：数据库端口（仅允许内网访问）

#### 控制台配置
| 协议 | 端口范围 | 授权对象 | 描述 |
|------|---------|---------|------|
| TCP | 3306/3306 | 172.16.0.0/12 | MySQL（内网） |
| TCP | 6379/6379 | 172.16.0.0/12 | Redis（内网） |

#### CLI 命令
```bash
# MySQL 仅允许内网访问
aliyun ecs AuthorizeSecurityGroup \
  --RegionId cn-beijing \
  --SecurityGroupId sg-bp1xxxxx \
  --IpProtocol tcp \
  --PortRange 3306/3306 \
  --SourceCidrIp 172.16.0.0/12 \
  --Priority 1 \
  --Description "MySQL-内网"
```

⚠️ **重要**：数据库端口不应开放给公网（0.0.0.0/0），这会带来严重安全风险

---

### 示例 5：开放多个连续端口

#### 控制台配置
| 协议 | 端口范围 | 授权对象 | 描述 |
|------|---------|---------|------|
| TCP | 8000/9000 | 0.0.0.0/0 | 应用端口范围 |

#### CLI 命令
```bash
# 开放端口范围 8000-9000
aliyun ecs AuthorizeSecurityGroup \
  --RegionId cn-beijing \
  --SecurityGroupId sg-bp1xxxxx \
  --IpProtocol tcp \
  --PortRange 8000/9000 \
  --SourceCidrIp 0.0.0.0/0 \
  --Priority 1 \
  --Description "应用端口范围"
```

---

## 安全最佳实践

### 1. 最小权限原则
- ✅ 只开放必要的端口
- ✅ 使用特定 IP 白名单而不是 `0.0.0.0/0`
- ❌ 不要开放所有端口（1-65535）

### 2. 端口授权对象配置建议

| 场景 | 推荐配置 | 安全级别 |
|------|---------|---------|
| **公共 Web 服务** | 80/443 → 0.0.0.0/0 | ⭐⭐⭐ 中等 |
| **管理端口（SSH）** | 22 → 特定IP/32 | ⭐⭐⭐⭐⭐ 高 |
| **数据库端口** | 3306/6379 → 内网段 | ⭐⭐⭐⭐ 较高 |
| **开发测试端口** | 8080 → 办公网段 | ⭐⭐⭐⭐ 较高 |

### 3. SSH 端口安全加固
```bash
# 推荐：修改 SSH 默认端口
sudo vim /etc/ssh/sshd_config
# 修改: Port 22 → Port 2222
sudo systemctl restart sshd

# 在安全组中：
# 1. 删除 22 端口规则
# 2. 添加 2222 端口规则，限制特定 IP
```

### 4. 定期审查安全组规则
```bash
# 检查是否有过度开放的规则
aliyun ecs DescribeSecurityGroupAttribute \
  --SecurityGroupId sg-bp1xxxxx \
  --RegionId cn-beijing \
  --Direction ingress | grep "0.0.0.0/0"
```

### 5. 使用安全组描述
为每条规则添加清晰的描述，便于后期管理：
- ✅ "MQTT服务-生产环境"
- ✅ "临时测试-2025-10-30到期"
- ❌ "test"、"临时"

### 6. 数据库访问控制
```bash
# 错误做法（高危）
SourceCidrIp: 0.0.0.0/0  # 数据库端口暴露给全网

# 正确做法
SourceCidrIp: 172.16.0.0/12      # 仅内网访问
# 或
SourceCidrIp: 1.2.3.4/32         # 仅特定 IP 访问
```

### 7. 临时开放端口管理
如需临时开放端口进行调试：
1. 在规则描述中标注到期时间
2. 调试完成后立即删除规则
3. 考虑使用更高的优先级（数字更大），便于识别

---

## 故障排查

### 问题 1：配置了安全组规则，但端口仍无法访问

#### 排查步骤

**步骤 1：检查服务器防火墙**
```bash
# 检查 firewalld 状态（CentOS/RHEL/Alibaba Cloud Linux）
sudo systemctl status firewalld

# 如果 firewalld 正在运行，需要同时开放端口
sudo firewall-cmd --zone=public --add-port=1883/tcp --permanent
sudo firewall-cmd --reload

# 或者临时关闭防火墙测试（不推荐生产环境）
sudo systemctl stop firewalld

# Ubuntu/Debian 检查 ufw
sudo ufw status

# 开放端口
sudo ufw allow 1883/tcp
```

**步骤 2：检查服务是否正在监听**
```bash
# 检查端口是否被监听
sudo netstat -tulnp | grep 1883
# 或
sudo ss -tulnp | grep 1883

# 应该看到类似输出：
# tcp  0  0 0.0.0.0:1883  0.0.0.0:*  LISTEN  12345/mosquitto
```

**步骤 3：验证安全组规则是否生效**
```bash
# 从外部服务器测试端口连通性
telnet 39.108.65.25 1883
# 或
nc -zv 39.108.65.25 1883
# 或
nmap -p 1883 39.108.65.25
```

**步骤 4：检查服务监听地址**
```bash
# 确认服务是否绑定到正确的网卡
# 监听 0.0.0.0 或 实例内网IP：正确 ✅
# 仅监听 127.0.0.1：错误 ❌（只允许本地访问）

# 以 Mosquitto 为例，检查配置文件
grep "listener" /etc/mosquitto/mosquitto.conf
# 应该配置为：
# listener 1883 0.0.0.0
# 而不是：listener 1883 127.0.0.1
```

---

### 问题 2：安全组规则数量达到上限

#### 解决方案

1. **合并端口范围**
   ```bash
   # 不推荐：多条规则
   端口 8001/8001
   端口 8002/8002
   端口 8003/8003

   # 推荐：合并为一条
   端口 8001/8003
   ```

2. **清理过期规则**
   - 定期检查并删除不再使用的规则
   - 删除测试环境的临时规则

3. **使用前缀列表**（适用于多个 IP 段）
   - 创建前缀列表管理多个 CIDR
   - 在规则中引用前缀列表

4. **申请配额提升**
   - 进入阿里云控制台 → 配额管理
   - 申请提升安全组规则数量上限

---

### 问题 3：规则配置正确但特定 IP 无法访问

#### 排查步骤

1. **检查授权对象配置**
   ```bash
   # 确认 IP 地址格式正确
   1.2.3.4/32      # ✅ 单个 IP
   1.2.3.0/24      # ✅ C 类网段
   1.2.3.4         # ❌ 缺少掩码
   ```

2. **检查优先级冲突**
   - 查看是否有更高优先级（数字更小）的拒绝规则
   - 规则匹配采用"优先级优先"原则

3. **检查网络路由**
   ```bash
   # 从客户端测试路由
   traceroute 39.108.65.25
   mtr 39.108.65.25
   ```

4. **检查是否被运营商封禁**
   - 某些运营商可能封禁特定端口（如 80、443、22）
   - 尝试使用其他网络或 VPN 测试

---

### 问题 4：修改规则后未立即生效

#### 解决方案

1. **检查修改状态**
   - 安全组规则通常立即生效（< 10 秒）
   - 刷新控制台页面确认修改已保存

2. **清除连接缓存**
   ```bash
   # 服务器端重启服务
   sudo systemctl restart mosquitto

   # 或重置所有连接（慎用）
   sudo conntrack -F
   ```

3. **检查是否选错安全组**
   - 确认修改的是实例关联的安全组
   - 一个实例可能关联多个安全组

---

### 问题 5：无法删除安全组规则

#### 可能原因
- 规则正在被实例使用
- 规则是系统默认规则（部分规则不可删除）

#### 解决方案
```bash
# 查询规则详情
aliyun ecs DescribeSecurityGroupAttribute \
  --SecurityGroupId sg-bp1xxxxx \
  --RegionId cn-beijing

# 强制删除（如果有权限）
aliyun ecs RevokeSecurityGroup \
  --RegionId cn-beijing \
  --SecurityGroupId sg-bp1xxxxx \
  --IpProtocol tcp \
  --PortRange 1883/1883 \
  --SourceCidrIp 0.0.0.0/0 \
  --Priority 1
```

---

## 验证端口开放

### 方法 1：使用 telnet
```bash
# 从本地或其他服务器测试
telnet 39.108.65.25 1883

# 成功输出示例：
# Trying 39.108.65.25...
# Connected to 39.108.65.25.
# Escape character is '^]'.

# 失败输出示例：
# Trying 39.108.65.25...
# telnet: Unable to connect to remote host: Connection refused
```

### 方法 2：使用 nc (netcat)
```bash
# 测试 TCP 端口
nc -zv 39.108.65.25 1883

# 成功输出：
# Connection to 39.108.65.25 1883 port [tcp/*] succeeded!

# 测试 UDP 端口
nc -zuv 39.108.65.25 53
```

### 方法 3：使用 nmap
```bash
# 扫描单个端口
nmap -p 1883 39.108.65.25

# 扫描多个端口
nmap -p 80,443,1883,8883 39.108.65.25

# 详细扫描
nmap -sV -p 1883 39.108.65.25
```

### 方法 4：使用 curl（仅 HTTP/HTTPS）
```bash
# 测试 HTTP
curl -I http://39.108.65.25:80

# 测试 HTTPS
curl -I https://39.108.65.25:443
```

### 方法 5：在线端口检测工具
- https://tool.chinaz.com/port/
- https://www.yougetsignal.com/tools/open-ports/
- https://ping.pe/

---

## 当前服务器配置参考

根据项目说明文档（CLAUDE.md），当前服务器配置如下：

### 服务器信息
- **公网 IP**：39.108.65.25
- **地域**：请在控制台确认（可能是华北或华东）
- **管理方式**：BT Panel（宝塔面板）

### 已开放的端口（推测）
根据现有服务，可能已开放以下端口：

| 端口 | 服务 | 说明 |
|-----|------|------|
| 22 | SSH | 远程管理 |
| 80 | HTTP | Nginx（多个网站） |
| 443 | HTTPS | Nginx（SSL） |
| 888 | phpMyAdmin | BT Panel 数据库管理 |
| 8888 | BT Panel | 宝塔面板（可能已修改） |

### MQTT 端口配置（如需开放）
根据项目需求，可能需要开放：

```bash
# 方案 1：仅开放加密端口（推荐）
端口 8883/8883 TCP → 0.0.0.0/0  "MQTT SSL"

# 方案 2：同时开放两个端口
端口 1883/1883 TCP → 0.0.0.0/0  "MQTT"
端口 8883/8883 TCP → 0.0.0.0/0  "MQTT SSL"
```

---

## 快速检查清单

配置端口放行前，请确认：

- [ ] 确定需要开放的端口号和协议类型（TCP/UDP）
- [ ] 确定授权对象（特定 IP 或 0.0.0.0/0）
- [ ] 登录阿里云控制台，找到实例所在地域
- [ ] 找到实例关联的安全组 ID
- [ ] 添加入方向规则，配置端口和授权对象
- [ ] 检查服务器防火墙（firewalld/ufw）是否也开放了该端口
- [ ] 检查服务是否正在监听该端口（netstat/ss）
- [ ] 从外部验证端口是否可访问（telnet/nc/nmap）
- [ ] 为规则添加清晰的描述信息
- [ ] 定期审查和清理不再使用的规则

---

## 相关资源

### 官方文档
- [阿里云 ECS 安全组概述](https://help.aliyun.com/zh/ecs/user-guide/security-groups-1)
- [添加安全组规则](https://help.aliyun.com/zh/ecs/user-guide/add-a-security-group-rule)
- [管理安全组规则](https://help.aliyun.com/zh/ecs/user-guide/manage-security-group-rules)
- [阿里云 CLI 文档](https://help.aliyun.com/zh/cli/)

### 帮助与支持
- 阿里云工单：https://workorder.console.aliyun.com/
- 阿里云社区：https://developer.aliyun.com/ask/

---

## 文档修订历史

| 版本 | 日期 | 修订内容 |
|------|------|---------|
| 1.0 | 2025-10-27 | 初始版本，完整端口配置指南 |

---

**文档维护**：本文档位于 `/home/admin/code/AWTRIX/mqtt/ALIYUN-PORT-CONFIG.md`

**相关文档**：
- [MQTT 认证配置指南](./MQTT-AUTH.md)
- [服务器性能报告](/root/server-performance-report.md)
- [CDN 优化指南](/root/cdn-optimization/CDN-README.md)
