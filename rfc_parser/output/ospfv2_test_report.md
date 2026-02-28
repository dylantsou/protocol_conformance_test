# OSPFv2 协议测试文档
## 测试点列表
| 类别 | 测试项 | 描述 |
|------|--------|------|
| Hello报文 | Network Mask字段验证 | 验证Hello报文中Network Mask与接口掩码一致 |
| Hello报文 | Hello Interval一致性 | 验证邻居间Hello Interval必须一致 |
| Hello报文 | Router Priority | 验证路由器优先级在0-255范围内 |
| Hello报文 | Router Dead Interval | 验证邻居失效时间必须一致 |
| Hello报文 | Options字段 | 验证OSPF选项能力标志位 |
| Hello报文 | DR/BDR选举 | 验证广播网络上DR/BDR选举正确性 |
| Hello报文 | 多邻居场景 | 验证多邻居环境下的Hello报文处理 |
| DD报文 | MTU字段验证 | 验证接口MTU值匹配 |
| DD报文 | DD Flags位 | 验证Init/More/MS位正确设置 |
| DD报文 | DD序列号 | 验证序列号递增和确认机制 |
| DD报文 | LSA摘要 | 验证LSA头部信息准确性 |
| LSR报文 | LS Type类型 | 验证LSA类型合法性(1-5) |
| LSR报文 | Link State ID | 验证链路状态ID正确性 |
| LSR报文 | Advertising Router | 验证通告路由器ID正确 |
| LSU报文 | LSA泛洪 | 验证LSA泛洪机制正确性 |
| LSU报文 | LSA数量 | 验证携带LSA数量正确 |
| LSU报文 | 重传处理 | 验证LSA重传列表维护 |
| LSA | LS Age计时 | 验证LSA老化时间递增 |
| LSA | Max Age处理 | 验证LSA达到最大老化时间后删除 |
| LSA | LS Sequence Number | 验证序列号递增和回绕 |
| LSA | LS Checksum | 验证LSA校验和正确性 |
| LSA | Router LSA | 验证Router LSA字段和类型 |
| LSA | Network LSA | 验证Network LSA包含所有DR邻居 |
| LSA | Summary LSA | 验证Summary LSA生成和泛洪 |
| LSA | AS-External LSA | 验证外部LSA生成和属性 |
| 认证 | 无认证 | 验证未启用认证时报文处理 |
| 认证 | 明文密码 | 验证简单密码认证机制 |
| 认证 | MD5认证 | 验证MD5认证密钥匹配 |
| 认证 | HMAC-SHA | 验证HMAC-SHA认证机制 |
| 认证 | 密钥ID | 验证多密钥环境切换 |
| 认证 | 序列号 | 验证防重放序列号递增 |
| 邻居关系 | 邻居发现 | 验证邻居发现和状态转换 |
| 邻居关系 | 2-Way状态 | 验证2-WAY状态建立 |
| 邻居关系 | 邻接形成 | 验证邻接关系建立过程 |
| 邻居关系 | 邻居失效 | 验证邻居失效检测和清除 |
| DR选举 | 优先级比较 | 验证DR/BDR按优先级选举 |
| DR选举 | Router ID比较 | 验证Router ID作为次要选举依据 |
| DR选举 | DR稳定性 | 验证DR不可抢占原则 |
| DR选举 | DR失效 | 验证DR失效后重新选举 |

## 测试值列表

### OSPF Header

#### 标准OSPF头部
描述: 标准OSPF Hello报文头部

字段值:
```json
{
  "Version": 2,
  "Type": 1,
  "Packet Length": 64,
  "Router ID": "192.168.1.1",
  "Area ID": "0.0.0.0",
  "Checksum": "0x0000",
  "Auth Type": 0,
  "Auth Data": "0x0000000000000000"
}
```

#### 启用MD5认证的头部
描述: 使用MD5认证的OSPF报文

字段值:
```json
{
  "Version": 2,
  "Type": 1,
  "Packet Length": 64,
  "Router ID": "10.0.0.1",
  "Area ID": "0.0.0.1",
  "Checksum": "0xFFFF",
  "Auth Type": 2,
  "Auth Data": "0x0000000000000001"
}
```

#### 启用HMAC-SHA认证的头部
描述: 使用HMAC-SHA认证的OSPF报文

字段值:
```json
{
  "Version": 2,
  "Type": 1,
  "Packet Length": 64,
  "Router ID": "172.16.0.1",
  "Area ID": "10.0.0.0",
  "Checksum": "0x1234",
  "Auth Type": 3,
  "Auth Data": "0xFFFFFFFFFFFFFFFF"
}
```

### Hello Packet

#### 标准Hello报文-广播网络
描述: 标准广播网络Hello报文

字段值:
```json
{
  "Network Mask": "255.255.255.0",
  "Hello Interval": 10,
  "Options": 2,
  "Router Priority": 1,
  "Router Dead Interval": 40,
  "Designated Router": "192.168.1.254",
  "Backup Designated Router": "192.168.1.253",
  "Neighbor": "192.168.1.2"
}
```

#### Hello报文-P2P网络
描述: 点对点网络Hello报文

字段值:
```json
{
  "Network Mask": "0.0.0.0",
  "Hello Interval": 10,
  "Options": 2,
  "Router Priority": 1,
  "Router Dead Interval": 40,
  "Designated Router": "0.0.0.0",
  "Backup Designated Router": "0.0.0.0",
  "Neighbor": "192.168.1.2"
}
```

#### Hello报文-NBMA网络
描述: NBMA网络Hello报文

字段值:
```json
{
  "Network Mask": "255.255.255.240",
  "Hello Interval": 30,
  "Options": 2,
  "Router Priority": 100,
  "Router Dead Interval": 120,
  "Designated Router": "10.0.0.1",
  "Backup Designated Router": "10.0.0.2",
  "Neighbor": "10.0.0.3"
}
```

#### Hello报文-边界条件测试
描述: Hello报文边界条件测试

字段值:
```json
{
  "Network Mask": "255.255.255.255",
  "Hello Interval": 1,
  "Options": 255,
  "Router Priority": 255,
  "Router Dead Interval": 1,
  "Designated Router": "255.255.255.255",
  "Backup Designated Router": "255.255.255.255",
  "Neighbor": "0.0.0.0"
}
```

#### Hello报文-最小值测试
描述: 最小值边界测试

字段值:
```json
{
  "Network Mask": "255.255.255.252",
  "Hello Interval": 1,
  "Options": 0,
  "Router Priority": 0,
  "Router Dead Interval": 4,
  "Designated Router": "0.0.0.0",
  "Backup Designated Router": "0.0.0.0",
  "Neighbor": "0.0.0.0"
}
```

### Database Description

#### 标准DD报文-初始化
描述: DD报文初始化位

字段值:
```json
{
  "Interface MTU": 1500,
  "Options": 2,
  "DD Flags": 7,
  "DD Sequence Number": 1000,
  "LSA Header": "\u5b8c\u6574\u7684LSA\u5934\u90e8\u4fe1\u606f"
}
```

#### DD报文-更多位
描述: DD报文更多位设置

字段值:
```json
{
  "Interface MTU": 9000,
  "Options": 34,
  "DD Flags": 6,
  "DD Sequence Number": 2000,
  "LSA Header": "LSA\u5934\u90e8\u4fe1\u606f"
}
```

#### DD报文-MTU不匹配
描述: MTU不匹配场景测试

字段值:
```json
{
  "Interface MTU": 576,
  "Options": 2,
  "DD Flags": 5,
  "DD Sequence Number": 1,
  "LSA Header": "LSA\u5934\u90e8"
}
```

#### DD报文-空DD
描述: 空DD报文测试

字段值:
```json
{
  "Interface MTU": 1500,
  "Options": 2,
  "DD Flags": 4,
  "DD Sequence Number": 1,
  "LSA Header": ""
}
```

### Link State Request

#### LSR-Router LSA请求
描述: 请求Router LSA

字段值:
```json
{
  "LS Type": 1,
  "Link State ID": "192.168.1.1",
  "Advertising Router": "192.168.1.1"
}
```

#### LSR-Network LSA请求
描述: 请求Network LSA

字段值:
```json
{
  "LS Type": 2,
  "Link State ID": "192.168.1.254",
  "Advertising Router": "192.168.1.254"
}
```

#### LSR-Summary LSA请求
描述: 请求Summary LSA(网络汇总)

字段值:
```json
{
  "LS Type": 3,
  "Link State ID": "10.0.0.0",
  "Advertising Router": "192.168.1.1"
}
```

#### LSR-AS-External LSA请求
描述: 请求AS-External LSA

字段值:
```json
{
  "LS Type": 5,
  "Link State ID": "8.8.8.0",
  "Advertising Router": "172.16.0.1"
}
```

### Link State Update

#### LSU-单LSA
描述: 携带单个LSA的LSU

字段值:
```json
{
  "Number of LSAs": 1
}
```

#### LSU-多个LSA
描述: 携带多个LSA的LSU

字段值:
```json
{
  "Number of LSAs": 100
}
```

#### LSU-最大LSA数量
描述: 最大LSA数量测试

字段值:
```json
{
  "Number of LSAs": 65535
}
```

### LSA Header

#### Router LSA
描述: Router LSA头部

字段值:
```json
{
  "LS Age": 0,
  "Options": 2,
  "LS Type": 1,
  "Link State ID": "192.168.1.1",
  "Advertising Router": "192.168.1.1",
  "LS Sequence Number": "0x80000001",
  "LS Checksum": "0x1234",
  "Length": 60
}
```

#### Network LSA
描述: Network LSA头部

字段值:
```json
{
  "LS Age": 3600,
  "Options": 2,
  "LS Type": 2,
  "Link State ID": "192.168.1.254",
  "Advertising Router": "192.168.1.254",
  "LS Sequence Number": "0x80000002",
  "LS Checksum": "0x5678",
  "Length": 40
}
```

#### Summary LSA
描述: Summary LSA头部

字段值:
```json
{
  "LS Age": 1800,
  "Options": 2,
  "LS Type": 3,
  "Link State ID": "10.0.0.0",
  "Advertising Router": "192.168.1.1",
  "LS Sequence Number": "0x80000003",
  "LS Checksum": "0xABCD",
  "Length": 28
}
```

#### AS-External LSA
描述: AS-External LSA头部

字段值:
```json
{
  "LS Age": 3600,
  "Options": 2,
  "LS Type": 5,
  "Link State ID": "8.8.8.0",
  "Advertising Router": "172.16.0.1",
  "LS Sequence Number": "0x80000001",
  "LS Checksum": "0xEF01",
  "Length": 36
}
```

#### LSA-Max Age
描述: 最大老化时间LSA

字段值:
```json
{
  "LS Age": 3600,
  "Options": 0,
  "LS Type": 1,
  "Link State ID": "192.168.1.1",
  "Advertising Router": "192.168.1.1",
  "LS Sequence Number": "0xFFFFFFFF",
  "LS Checksum": "0x0000",
  "Length": 60
}
```

### Authentication

#### 无认证
描述: 不启用认证

字段值:
```json
{
  "Auth Type": 0,
  "Auth Key ID": 0,
  "Auth Data Length": 0,
  "Auth Crypto Sequence Number": 0,
  "Auth Data": "0x0000000000000000"
}
```

#### 明文密码认证
描述: 简单明文密码认证

字段值:
```json
{
  "Auth Type": 1,
  "Auth Key ID": 0,
  "Auth Data Length": 0,
  "Auth Crypto Sequence Number": 0,
  "Auth Data": "0x3132333435363738"
}
```

#### MD5认证
描述: MD5认证

字段值:
```json
{
  "Auth Type": 2,
  "Auth Key ID": 1,
  "Auth Data Length": 16,
  "Auth Crypto Sequence Number": 100,
  "Auth Data": "0x5eeb8b6d6c4d8a9f3e2b1c0d5e6f7a8b"
}
```

#### HMAC-SHA-256认证
描述: HMAC-SHA-256认证

字段值:
```json
{
  "Auth Type": 3,
  "Auth Key ID": 2,
  "Auth Data Length": 32,
  "Auth Crypto Sequence Number": 200,
  "Auth Data": "0xaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"
}
```

#### HMAC-SHA-512认证
描述: HMAC-SHA-512认证

字段值:
```json
{
  "Auth Type": 5,
  "Auth Key ID": 3,
  "Auth Data Length": 64,
  "Auth Crypto Sequence Number": 300,
  "Auth Data": "0xbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb"
}
```
