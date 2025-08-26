---
title: "接入说明"
weight: 21
---
# 接入说明

## 接入测试

请参考如下Firebase文档开启调试模式后，在DebugView检查是否收到测试设备的自定义事件打点。

{% embed url="https://firebase.google.cn/docs/analytics/debugview?hl=zh-cn#android" %}
Firebase 调试事件文档
{% endembed %}

## Remote Config接入

Firebase Remote Config可以用于定义应用中的参数并在云端更新它们的值。这样，您无需更新应用即可修改应用的外观和行为。本SDK已经内置了Remote Config能力，要使用此能力，你应该在项目的 res/xml 目录下新建一个名为 remote\_config\_defaults.xml 的文件，其中应该包含以下几项：

```xml
<?xml version="1.0" encoding="utf-8"?>

<defaultsMap>
    <!-- Taichi 方案使用 -->
    <entry>
        <key>AdLTV_OneDay_Top50Percent</key>
        <value>0.5</value>
    </entry>

    <entry>
        <key>AdLTV_OneDay_Top40Percent</key>
        <value>0.5</value>
    </entry>

    <entry>
        <key>AdLTV_OneDay_Top30Percent</key>
        <value>0.5</value>
    </entry>

    <entry>
        <key>AdLTV_OneDay_Top20Percent</key>
        <value>0.5</value>
    </entry>

    <entry>
        <key>AdLTV_OneDay_Top10Percent</key>
        <value>0.5</value>
    </entry>
</defaultsMap>

```

如果你使用 Admob Waterfall Ads 广告模块，你需要再加入以下内容，注意务必填入你的项目所使用的自定义广告瀑布流id值，不要留空：

```xml
    <entry>
        <key>WaterFallAdIdsInterstitial4</key>
        <value> </value>
    </entry>

    <entry>
        <key>WaterFallAdIdsRewarded4</key>
        <value> </value>
    </entry>

    <entry>
        <key>WaterFallAdIdsBanner4</key>
        <value> </value>
    </entry>
```

