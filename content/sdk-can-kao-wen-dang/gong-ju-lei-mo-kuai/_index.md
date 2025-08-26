---
title: "工具类模块"
weight: 25
description: 工具类模块为游戏项目提供检查是否是chromebook、复制指定内容、分享指定内容、打开外部网页等功能。
---
# 工具类模块

工具类模块作为GameSDK的基础模块之一，已经被包含在了GameSDK的Core库中。

你可以使用此SDK完成一些“零碎”的功能，包括：

1. 检查用户是否使用ChromeBook以进行适配
2. 跳转到应用商店进行评分
3. 唤起系统的分享接口
4. 复制指定文本到剪贴板
5. 使用系统Toast发送内容
6. 获取设备的总内存/可用内存
7. 生成随机长度的UUID字符串
8. 打开一个外部URL
9. 使用系统接口发送邮件
10. 获取安卓层面的Density值（仅对Unity生效）

{{< hint type="success" >}}
本工具类模块对应的方法接口类为 com.shxysoft.gamesdk.core.util.UtilSdk
{{< /hint >}}

## 初始化

{{< hint type="warning" >}}
工具类模块的初始化会在基础功能模块的初始化中自动进行，你只需使用基础功能模块中的初始化方法。
{{< /hint >}}

## 公用方法

| 方法类型        | 方法描述                                                      |
| ----------- | --------------------------------------------------------- |
| bool        | <p>checkChromeBook<br>检查当前设备是否是ChromeBook</p>             |
| void        | <p>doRate<br>跳转应用商店进行评分</p>                               |
| void        | <p>doShareText)<br>分享指定的文本</p>                            |
| void        | <p>copyToClipboard<br>将指定文本复制到剪贴板</p>                     |
| void        | <p>showToast<br>使用系统toast进行提示</p>                         |
| int         | <p>getTotalMemory<br>获得设备总内存（MB）</p>                      |
| int         | <p>getAvailableMemory<br>获得设备当前可用内存（MB）</p>               |
| std::string | <p>generateRandomUUIDString<br>获取指定长度的UUID字符串</p>         |
| void        | <p>openWebUrl<br>打开指定的外部链接</p>                            |
| void        | <p>sendEmail<br>发送指定主题和指定内容的邮件到指定收件人</p>                  |
| float       | <p>GetAndroidDensity<br>（仅限Unity）获取Android层面的Density值</p> |