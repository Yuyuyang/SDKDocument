---
title: "三方登录模块"
weight: 27
description: 三方登录模块目前支持Facebook和Google两种登录模式，你可以使用此模块并配合远程数据模块实现用户存档功能。
---
# 三方登录模块

三方登录模块使用如下GameSDK功能库：

<table><thead><tr><th width="145">功能库</th><th>Gradle依赖项</th><th width="104">最新版本</th><th>说明</th></tr></thead><tbody><tr><td>Login</td><td>om.shxysoft.gamesdk:gamesdk-login</td><td>1.0.0</td><td>提供三方登录功能支持</td></tr></tbody></table>

{{< hint type="success" >}}
本三方登录模块对应的方法接口类为 com.shxysoft.gamesdk.core.login.LoginSdk
{{< /hint >}}

## 初始化

### init&#x20;

在Activity的onCreat()方法中调用此方法以完成此功能库的初始化。

```java
 public static void init(Activity activity, String googleClientId)
```

**返回值**

无

**参数值**

| 参数名            | 参数描述                       |
| -------------- | -------------------------- |
| activity       | 一个android activity         |
| googleClientId | 一个string值，表示项目的Google客户端ID |

### handleFacebookLoginResult

如果你希望使用Facebook作为三方登录方式之一，请在Activity的onActivityResult方法中调用此方法以监听Facebook的登录结果。

```java
protected void onActivityResult(final int requestCode, final int resultCode, final Intent data) {
    super.onActivityResult(requestCode, resultCode, data);
    LoginSdk.handleFacebookLoginResult(requestCode, resultCode, data);
    ...
}
```

#### 返回值

无

#### 参数值

| 参数名         | 参数描述                           |
| ----------- | ------------------------------ |
| requestCode | 一个int值，activity收到的request code |
| resultCode  | 一个int值，activity收到的result code  |
| data        | 一个Intent类型，activity收到的result数据 |

## 公开方法

| 方法类型        | 方法描述                                                                              |
| ----------- | --------------------------------------------------------------------------------- |
| void        | <p>login<br>使用指定的第三方登录方式进行登录</p>                                                  |
| bool        | <p>checkLoginedForAndroid(LoginType type)<br>（供Android平台使用）检查指定第三方登录方式是否进行了登录</p> |
| std::string | <p>getUid(LoginType type)<br>获取指定的第三方登录方式的OpenId</p>                              |
| void        | <p>logout(LoginType type)<br>登出指定的第三方登录方式</p>                                     |