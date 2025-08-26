---
title: "Facebook模块"
weight: 17
description: 此模块引入facebook提供的事件监测能力和其他自动监测能力。
---
# Facebook模块

Facebook本模块对Facebook提供的事件打点能力进行了封装，通过此模块你可以使用Facebook提供的事件自动记录能力，也可以进行手动的事件打点。

远程数据模块使用如下GameSDK功能库：

<table><thead><tr><th width="145">功能库</th><th>Gradle依赖项</th><th width="104">最新版本</th><th>说明</th></tr></thead><tbody><tr><td>Facebook</td><td>com.shxysoft.gamesdk:gamesdk-facebook</td><td>1.0.0</td><td>提供Facebook的手动和自动打点能力</td></tr></tbody></table>

{{< hint type="info" >}}
本Facebook模块对应的方法接口类为 com.shxysoft.gamesdk.core.facebook.FaceBookSdk
{{< /hint >}}

## 初始化

### init(Activity activity, boolean isDebug)

初始化Facebook SDK。推荐在Java的Activity类中的onCreate()方法中进行调用。

```java
public static void init(Activity activity, boolean isDebug)
```

#### 返回值

无

#### 参数值

| 参数名      | 参数描述                     |
| -------- | ------------------------ |
| activity | 安卓Activity               |
| isDebug  | 一个boolean值，表示是否开启debug模式 |

## 公开方法

| 方法类型 | 方法详情                            |
| ---- | ------------------------------- |
| void | <p>logEvent<br>上传一个无参数自定义事件</p> |
| void | <p>logEvent<br>上传一个有参数自定义事件</p> |