---
title: "基础功能模块"
weight: 13
description: 基础功能模块是GameSDK中其他模块的底层模块。
---
# 基础功能模块

作为GameSDK的基础模块，此模块已经被包含在了GameSDK的Core库中。

{{< hint type="success" >}}
本基础功能模块对应的方法接口类为 com.shxysoft.gamesdk.core.base.BaseSdk
{{< /hint >}}

## 初始化

{{< hint type="success" >}}
在初始化此模块时，会自动初始化事件记录模块（Firebase）和工具类模块。
{{< /hint >}}

### init

使用一个Activity初始化此SDK，并默认开启游戏日志的打印

```java
public static void init(Activity activity)
```

#### 返回值

无

#### 参数值

| 参数名      | 参数描述        |
| -------- | ----------- |
| activity | 安卓的Activity |

### init

使用一个Activity初始化此SDK，并将游戏日志的打印控制布尔值设置为指定值

```java
public static void init(Activity activity, boolean needShowLog)
```

返回值

无

参数值

| 参数名         | 参数描述               |
| ----------- | ------------------ |
| activity    | 安卓的Activity        |
| needShowLog | 一个bool值，表示是否需要打印日志 |