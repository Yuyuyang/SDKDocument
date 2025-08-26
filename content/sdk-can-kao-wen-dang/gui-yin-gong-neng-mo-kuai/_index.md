---
title: "归因功能模块"
weight: 10
description: 归因功能模块提供对用户的追踪和统计，同时也提供广告、内购等的收益记录。
---
# 归因功能模块

归因功能模块支持如下两种GameSDK功能库，以提供不同的归因支持：

<table><thead><tr><th width="135">功能库</th><th width="288">Gradle依赖项</th><th width="104">最新版本</th><th>说明</th></tr></thead><tbody><tr><td>Adjust</td><td>com.shxysoft.gamesdk:gamesdk-attribution-adjustadapter</td><td>1.1.3</td><td>提供Adjust归因支持</td></tr><tr><td>AppsFlyer</td><td>com.shxysoft.gamesdk:gamesdk-attribution-appsflyeradapter</td><td>1.2.1</td><td>提供AppsFlyer归因支持</td></tr><tr><td>Singular</td><td>com.shxysoft.gamesdk:gamesdk-attribution-singularadapter</td><td>1.0.6</td><td>提供Singular归因支持</td></tr></tbody></table>

{{< hint type="success" >}}
本归因功能模块对应的方法接口类为 com.shxysoft.gamesdk.core.attribution.AttrSdk
{{< /hint >}}

## 初始化

### initialize(Application application, String appToken, String inAppPurchaseToken, boolean isDebug)

初始化Attr SDK，推荐在Application类中调用。此方法适用于Adjust和AppsFlyer。

```java
public static void initialize(Application application, String appToken, String inAppPurchaseToken, boolean isDebug)
```

**返回值**

无

**参数值**

| 参数名                | 参数详情                                      |
| ------------------ | ----------------------------------------- |
| application        | 一个android application，表示安卓application     |
| appToken           | 一个string值，表示归因平台的appid                    |
| inAppPurchaseToken | 一个string值，表示归因平台的内购token（仅在使用Adjust归因时需要） |
| isDebug            | 一个boolean值，表示是否开启debug模式                  |

### initialize(Activity activity, String sdkKey, String sdkSecret)

初始化Attr SDK，此方法适用于Singular。

```java
public static void initialize(Activity activity, String sdkKey, String sdkSecret)
```

**返回值**

&#x20;无

**参数值**

| 参数名       | 参数详情                             |
| --------- | -------------------------------- |
| activity  | 一个安卓activity                     |
| sdkKey    | 一个string值，表示Singular使用的sdkKey    |
| sdkSecret | 一个string值，表示Singular使用的sdkSecret |

## 公开方法

| 方法类型 | 方法详情                                  |
| ---- | ------------------------------------- |
| void | <p>trackEvent<br>上传无参数自定义事件到归因SDK</p> |
| void | <p>trackEvent<br>上传有参数自定义事件到归因SDK</p> |