---
title: "本地通知模块"
weight: 33
description: 本地通知模块可以在指定时间为用户设备发送通知，以召回老用户或在特定时间提醒用户。
---
# 本地通知模块

本地通知模块作为GameSDK的基础模块之一，已经被包含在了GameSDK的Core库中。

你可以使用SDK内置的通知样式，也可以使用自定义的通知样式。

{{< hint type="success" >}}
本事件记录模块对应的方法接口类为 com.shxysoft.gamesdk.core.notification.local.NotificationSdk
{{< /hint >}}

## 初始化

本SDK的Android版本初始化在Java的Activity类的onCreat()方法中执行。

### init

```java
public static void init(Activity activity)
```

**返回值**

无

**参数值**

| 参数名      | 参数描述          |
| -------- | ------------- |
| activity | 一个安卓的Activity |

对于unity版本，你可以使用 NotificationSdk.cs 中的如下方法进行初始化：

```csharp
public static void InitNotificationSdk()
```

## 公开方法

| 方法类型 | 方法描述                                       |
| ---- | ------------------------------------------ |
| void | <p>sendAlarmRemind<br>发送默认样式的通知</p>        |
| void | <p>sendCustomAlarmRemind<br>发送自定义样式的通知</p> |
| void | <p>cancelAlarmRemind<br>取消指定的通知</p>        |