# GitBook 到 Hugo-book 迁移计划

## 项目概述
将位于 `C:\Users\翟宇翔\Documents\Gitbook` 的 GitBook 导出的 Markdown 文档迁移到 `C:\Users\翟宇翔\Documents\GameSDK` 的 Hugo 项目中，使用 hugo-book 主题进行部署。

## 文件结构分析

### GitBook 源文件结构
```
Gitbook/
├── README.md (欢迎)
├── SUMMARY.md (目录结构)
├── jie-ru-shuo-ming/
│   ├── README.md (接入说明)
│   ├── cocos2dxaxmol-yin-qing-jie-ru-shuo-ming.md
│   └── unity-yin-qing-jie-ru-shuo-ming.md
├── sdk-can-kao-wen-dang/
│   ├── README.md (SDK参考文档)
│   ├── ji-chu-gong-neng-mo-kuai.md (基础功能模块)
│   ├── guang-gao-gong-neng-mo-kuai/
│   │   ├── README.md
│   │   ├── fang-fa-xiang-qing.md (方法详情)
│   │   └── jie-ru-shuo-ming.md (接入说明)
│   └── ... (其他模块)
├── yi-lai-shuo-ming.md (依赖说明)
└── geng-xin-ri-zhi.md (更新日志)
```

### Hugo 目标文件结构
```
GameSDK/
├── content/
│   ├── en/ (英文内容 - 暂时为空)
│   ├── zh/ (中文内容 - 主要工作目录)
│   └── he/ (希伯来语内容 - 暂时为空)
├── themes/
│   └── hugo-book/ (已配置的主题)
├── hugo.toml (站点配置)
└── ...
```

## 迁移任务详细说明

### 1. 目录结构映射
根据 SUMMARY.md 文件，将 GitBook 的目录结构映射到 Hugo 的 content.zh 目录：

```
content.zh/
├── _index.md (来自 Gitbook/README.md)
├── jie-ru-shuo-ming/
│   ├── _index.md (来自 Gitbook/jie-ru-shuo-ming/README.md)
│   ├── cocos2dxaxmol-yin-qing-jie-ru-shuo-ming.md
│   └── unity-yin-qing-jie-ru-shuo-ming.md
├── sdk-can-kao-wen-dang/
│   ├── _index.md (来自 Gitbook/sdk-can-kao-wen-dang/README.md)
│   ├── ji-chu-gong-neng-mo-kuai.md
│   ├── guang-gao-gong-neng-mo-kuai/
│   │   ├── _index.md (来自 README.md)
│   │   ├── fang-fa-xiang-qing.md
│   │   └── jie-ru-shuo-ming.md
│   └── ... (其他模块)
├── yi-lai-shuo-ming.md
└── geng-xin-ri-zhi.md
```

### 2. Markdown 文件格式转换

#### Front Matter 添加
所有 Markdown 文件需要添加 Hugo 要求的 front matter：

```markdown
---
title: "页面标题"
weight: 1  # 根据在目录中的位置确定
---

# 原始内容...
```

#### GitBook 特有语法处理
需要将 GitBook 特有的语法转换为 Hugo 支持的格式：

1. `{% hint style="success" %}...{% endhint %}` → Hugo shortcode 或 HTML div
2. 其他自定义标签需要相应转换

### 3. 实现步骤

1. 创建迁移脚本，遍历 GitBook 目录
2. 解析 SUMMARY.md 文件，建立目录结构映射
3. 读取每个 Markdown 文件，转换格式并添加 front matter
4. 按照映射结构将文件写入 content.zh 目录
5. 测试生成的网站功能

## 迁移脚本设计

### 主要功能
1. 读取 GitBook 目录结构
2. 解析 SUMMARY.md 建立导航结构
3. 转换 Markdown 文件格式
4. 生成符合 Hugo 要求的文件结构

### 技术选型
使用 Python 脚本实现迁移工具，利用其文件操作和文本处理能力。

## 验证计划
1. 运行 Hugo 服务器验证网站能否正常启动
2. 检查菜单和导航是否正确显示
3. 验证所有页面内容是否正确显示
4. 检查特殊语法是否正确转换