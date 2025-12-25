# 特效武器模组

这是一个Minecraft Bedrock Edition的特效武器模组，新增了两把强大的特效剑。

## 修复内容

### 版本更新
- 更新物品定义format_version至1.20.0，避免"Holiday Creator Features"错误

### API兼容性修复
- 修复雷击召唤方法，使用`System.CreateEngineEntityByTypeStr("minecraft:lightning_bolt", ...)`替代不存在的`SummonLightning`
- 修复范围伤害方法，使用`GetEntitiesAround`替代错误的`GetEntitiesInSquareArea`
- 移除重复的代码行，修复语法错误

### 网易ModAPI适配
- 完全基于网易最新ModAPI开发
- 使用正确的实体创建和管理方法
- 确保与网易平台兼容

## 武器介绍

### 缥缈之刃 (Ethereal Blade)
- **标识符**: `demo1:ethereal_blade`
- **基础伤害**: 8点
- **耐久度**: 1561
- **特效**:
  - 雷击 (30%基础概率，可被锋利附魔提升)
  - 瞬移到敌人身后 (20%基础概率，可被锋利附魔提升)
  - 范围伤害 (25%基础概率，可被锋利附魔提升，范围3格，基础伤害4点)
  - 青色霓虹光效

### 银弑之刃 (Silver Slayer)
- **标识符**: `demo1:silver_slayer`
- **基础伤害**: 9点
- **耐久度**: 1561
- **特效**:
  - 雷击 (40%基础概率，可被锋利附魔提升)
  - 瞬移到敌人身后 (30%基础概率，可被锋利附魔提升)
  - 范围伤害 (35%基础概率，可被锋利附魔提升，范围4格，基础伤害6点)
  - 白色霓虹光效

## 附魔适配

两把武器都支持所有原版附魔，特别是：
- **锋利**: 提升特效触发概率
- **耐久**: 增加武器耐久
- **抢夺**: 增加掉落物
- **火焰附加**: 附加火焰伤害

## 使用方法

### 获取武器
在游戏中输入以下命令：

```
/giveweapon ethereal_blade    # 获取缥缈之刃
/giveweapon silver_slayer     # 获取银弑之刃
```

### 战斗机制
- 攻击敌对生物时有概率触发各种特效
- 特效触发概率会根据武器上的锋利附魔等级自动提升
- 霓虹光效会在客户端播放，提供视觉反馈

## 技术实现

- 使用QuMod框架开发
- 服务端处理战斗逻辑和特效触发
- 客户端处理粒子效果和音效
- 支持完整的附魔系统适配

## 文件结构

```
demo1/
├── A0b7aeb2798a14e3dab9b4ca6b7ac7fbaB/  # 行为包
│   ├── demo1Scripts/
│   │   ├── Server.py                 # 服务端逻辑
│   │   ├── Client.py                 # 客户端特效
│   │   └── QuModLibs/                # QuMod框架
│   ├── items/
│   │   ├── ethereal_blade.json       # 缥缈之刃定义
│   │   └── silver_slayer.json        # 银弑之刃定义
│   └── manifest.json                 # 行为包清单
└── A0b7aeb2798a14e3dab9b4ca6b7ac7fbaR/  # 资源包
    ├── textures/
    │   └── items/
    │       ├── ethereal_blade.png    # 缥缈之刃纹理 (需要创建)
    │       └── silver_slayer.png     # 银弑之刃纹理 (需要创建)
    ├── texts/
    │   └── zh_CN.lang                # 中文语言文件
    └── manifest.json                 # 资源包清单
```

## 🎨 纹理文件创建指南

### 纹理规格
- **格式**: PNG (便携式网络图形)
- **尺寸**: 32x32 像素 (Minecraft物品标准尺寸)
- **颜色深度**: 32位 (支持透明度)
- **文件名**: 与物品identifier匹配

### 缥缈之刃 (ethereal_blade.png)
**设计建议**:
- 主色调: 青色 (#00FFFF) 到蓝色渐变
- 效果: 霓虹发光效果，带有光晕
- 风格: 科幻风格，未来感剑刃
- 元素: 剑身有流动的光效，护手带有几何图案

**创建步骤**:
1. 使用Photoshop、GIMP或Paint.NET等图像编辑软件
2. 创建新文件: 32x32像素
3. 绘制剑的轮廓 (参考Minecraft钻石剑形状)
4. 添加青色渐变和发光效果
5. 保存为PNG格式到 `textures/items/ethereal_blade.png`

### 银弑之刃 (silver_slayer.png)
**设计建议**:
- 主色调: 纯白色 (#FFFFFF) 到银色 (#C0C0C0)
- 效果: 金属光泽，高对比度
- 风格: 优雅而致命，带有银色光晕
- 元素: 剑刃锋利，护手精致，整体散发银光

**创建步骤**:
1. 使用Photoshop、GIMP或Paint.NET等图像编辑软件
2. 创建新文件: 32x32像素
3. 绘制剑的轮廓 (参考Minecraft钻石剑形状)
4. 添加银色金属质感和光泽效果
5. 保存为PNG格式到 `textures/items/silver_slayer.png`

### 纹理制作提示
- **透明背景**: 确保背景完全透明
- **像素艺术**: 使用像素风格，保持Minecraft美学
- **发光效果**: 为霓虹效果添加柔和的光晕
- **对比度**: 确保在游戏中清晰可见
- **测试**: 在游戏中测试纹理是否正确显示

### 替代方案
如果不会制作纹理，可以：
1. 使用现有Minecraft纹理作为基础
2. 从纹理包网站下载类似风格的剑纹理
3. 使用在线纹理生成器创建基础版本