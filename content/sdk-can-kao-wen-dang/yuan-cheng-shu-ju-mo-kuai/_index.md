---
title: "远程数据模块"
weight: 30
description: >-
---
# 远程数据模块

远程数据模块使用如下GameSDK功能库：此模块依赖三方登录模块，请

<table><thead><tr><th width="145">功能库</th><th>Gradle依赖项</th><th width="104">最新版本</th><th>说明</th></tr></thead><tbody><tr><td>RemoteData</td><td>com.shxysoft.gamesdk:gamesdk-data-remote</td><td>1.0.2</td><td>提供与服务器进行交互的功能</td></tr></tbody></table>

{{< hint type="info" >}}
本远程数据模块对应的方法接口类为 com.shxysoft.gamesdk.core.data.remote.RemoteDataSdk
{{< /hint >}}

## 初始化

### init

在Java的Activity类中的onCreat()方法中调用。

```java
public static void init(Activity activity, String url, String appId)
```

#### 返回值

无

#### 参数值

| 参数名      | 参数描述                    |
| -------- | ----------------------- |
| activity | Android activity        |
| url      | 一个String值，表示要使用的远端服务器地址 |
| appId    | 一个String值，表示要使用的应用id    |

## 公用方法

| 方法类型        | 方法描述                                                    |
| ----------- | ------------------------------------------------------- |
| void        | <p>postUserData<br>保存用户数据到远端服务器</p>                     |
| void        | <p>getUserDataByUid<br>根据用户的Uid获取远端数据</p>               |
| void        | <p>getUserDataByOpenId<br>根据用户的登录方式和对应的OpenId获取远端数据</p> |
| void        | <p>getRankData<br>获取排行榜数据</p>                           |
| void        | <p>getEventStatus<br>获取活动详情</p>                         |
| std::string | <p>getUid<br>获取服务器返回的Uid</p>                            |
| std::string | <p>getOpenId<br>获取登录方式对应的OpenId</p>                     |
| int         | <p>getIntValue<br>获取远端数据中的int值</p>                      |
| long        | <p>getLongValue<br>获取远端数据中的long值</p>                    |
| double      | <p>getDoubleValue<br>获取远端数据中的double值</p>                |
| bool        | <p>getBoolValue<br>获取远端数据中的bool值</p>                    |
| std::string | <p>getStringValue<br>获取远端数据中的string值</p>                |
| std::string | <p>getProperty<br>根据键获取远端数据中的property值，这是一个字符串</p>      |
| void        | <p>deleteUserData<br>删除用户的远端数据</p>                      |