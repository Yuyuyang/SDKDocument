---
title: "PAD模块"
weight: 36
description: 此模块支持Google Play提供的Play Asset Delivery功能特性
---
# PAD模块

Play Asset Delivery (PAD) 将 app bundle 的优势带到游戏中。它允许超过 200 MB 的游戏替换旧版扩展文件 (OBB)，方法是将包含游戏所需的所有资源的单个工件发布到 Play。PAD 提供了灵活的分发模式、自动更新、压缩和增量修补功能，并且可免费使用。

Play Asset Delivery 使用资源包，资源包由资源（如纹理、着色器和声音）组成，但不包含可执行代码。通过动态分发，您可以按照三种分发模式（即，安装时分发、快速跟进式分发和按需分发）自定义如何以及何时将各个资源包下载到设备上。

内购功能模块使用如下GameSDK功能库：

| 功能库 | Gradle依赖项                        | 最新版本  | 说明                        |
| --- | -------------------------------- | ----- | ------------------------- |
| PAD | com.shxysoft.gamesdk:gamesdk-pad | 1.0.2 | 提供Play Asset Delivery功能支持 |

要具体了解PAD的更多细节，请参阅如下官方链接：\


{% embed url="https://developer.android.com/guide/playcore/asset-delivery" %}
About Play Asset Delivery
{% endembed %}

{{< hint type="success" >}}
本PAD模块对应的方法接口类为 com.shxysoft.gamesdk.core.pad.PADSdk
{{< /hint >}}

## 初始化

### init

初始化 PAD SDK。推荐在Java的Activity类中的onCreate()方法中进行调用。

```java
public static void init(Activity activity)
```

对于Unity，你可以使用如下方法进行调用：

```csharp
public static void InitPADSdk()
```

返回值

无

参数值

| 参数名称     | 参数含义         |
| -------- | ------------ |
| activity | 一个安卓activity |

## 公用方法

| 方法类型 | 方法描述                                        |
| ---- | ------------------------------------------- |
| void | <p>getAssetStatus<br>获取指定名称的资产状态</p>        |
| void | <p>fetchAssets<br>开始下载指定名称的资产</p>           |
| void | <p>getAssetPath<br>获取指定名称的资产的路径</p>         |
| void | <p>cancelAssetDownload<br>尝试取消指定名称的资产下载</p> |
| void | <p>removeAsset<br>从本地移除指定名称的资产</p>          |
| void | <p>registerListener<br>注册资产下载实时监听器</p>      |
| void | <p>unregisterListener<br>取消资产下载实时监听器</p>    |