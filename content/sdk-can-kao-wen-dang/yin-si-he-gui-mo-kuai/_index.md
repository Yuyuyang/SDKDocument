---
title: "隐私合规模块"
weight: 22
description: >-
---
# 隐私合规模块

隐私合规模块支持如下两种GameSDK功能库，请选择与广告功能模块对应的功能库进行使用。

<table><thead><tr><th width="149">功能库</th><th>Gradle依赖项</th><th width="104">最新版本</th><th>说明</th></tr></thead><tbody><tr><td>Admob CMP</td><td>com.shxysoft.gamesdk:gamesdk-cmp-admobadapter</td><td>2.0.1</td><td>为Admob广告聚合提供隐私合规支持</td></tr><tr><td>Max CMP</td><td>com.shxysoft.gamesdk:gamesdk-cmp-maxadapter</td><td>1.1.1</td><td>为Max广告聚合提供隐私合规支持</td></tr></tbody></table>

{{< hint type="success" >}}
本隐私合规模块对应的方法接口类为 com.shxysoft.gamesdk.core.cmp.CMPSdk
{{< /hint >}}



## 初始化

### init

初始化GDPR SDK。在Java的Activity类中的onCreate()方法中进行调用。

```java
public static void init(Activity activity, String mediationName, boolean isDebug)
```

#### 返回值

无

#### 参数值

| 参数名           | 参数描述                                                               |
| ------------- | ------------------------------------------------------------------ |
| activity      | Android activity                                                   |
| mediationName | ~~一个String值，表示广告聚合名称，可使用"Admob"和"AppLovin"。~~ 此参数将在下个GameSDK更新中移除。 |
| isDebug       | 一个boolean值，表示是否是Debug模式                                            |

## 公开方法

| 方法类型 | 方法描述                                         |
| ---- | -------------------------------------------- |
| void | <p>setURL<br>设置隐私协议和用户协议的URL。仅对Max广告聚合生效</p> |
| void | <p>startGDPR<br>开始GDPR流程</p>                 |
| void | <p>updateGDPR<br>启动更新GDPR表单流程</p>            |
| bool | <p>isGDPRCountry<br>判断用户是否在GDPR国家</p>        |
| int  | <p>getAdLevels<br>获取用户当前的广告等级</p>            |