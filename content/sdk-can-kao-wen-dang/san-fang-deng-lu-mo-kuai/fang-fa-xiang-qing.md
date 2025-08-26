---
title: "方法详情"
weight: 28
---
# 方法详情

{{< hint type="info" >}}
&#x20;qq请阅读接入说明部分以获得
{{< /hint >}}



## 公开方法详情

### 参数说明

ji尽管C++和C#的语法略有不同，我们仍然规定必要参数含义如下：

LoginType 登录类型

```
Apple = 0
FaceBook = 1
Google = 2
Unknown = 3
```

ErrorType 错误类型

```
NoError = 0
UserCanceled = 1
NotSupport = 2
OtherError = 3
```

### login

使用指定第三方登录方式进行登录。

Cocos2dx:

```cpp
void login(std::function<void(std::string, LoginType, ErrorType)> callback, LoginType type)
```

Unity:

```csharp
public static void Login(GameSdkStringIntIntParamVoidCallback callback, ThirdPartyType thirdPartyType)
```

#### 返回值

无

#### 参数值

| 参数名      | 参数描述                                                                                                                                                        |
| -------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------- |
| callback | <p>一个(string, int, int)类型的回调函数，在登录完成后会调用此回调函数，其中：<br>1. std::string类型参数：本次登录获得的OpenId<br>2. LoginType/第一个int：本次的登录类型。<br>3. ErrorType/第二个int：本次登录的错误类型。</p> |
| type     | 一个LoginType类型的参数，表示本次的登录类型，其中1为Facebook，2为Google。                                                                                                           |

### checkLoginedForAndroid

检查指定第三方登录方式是否已经登录。

Cocos2dx:

```cpp
bool checkLoginedForAndroid(LoginType type)
```

Unity:

```csharp
public static bool CheckLogined(ThirdPartyType thirdPartyType)
```

#### 返回值

一个bool值，表示要检查的登录类型是否已经登录

#### 参数值

| 参数名  | 参数描述                                                  |
| ---- | ----------------------------------------------------- |
| type | 一个LoginType类型的参数，表示本次的要检查的登录类型，其中1为Facebook，2为Google。 |

### getOpenId

获取指定第三方登录方式的OpenId。

Cocos2dx:

```cpp
std::string getOpenId(LoginType type)
```

Unity:

```csharp
public static string GetOpenId(ThirdPartyType thirdPartyType)
```

#### 返回值

一个std::string值，表示指定第三方登录方式的OpenId

#### 参数值

| 参数名  | 参数描述                                              |
| ---- | ------------------------------------------------- |
| type | 一个LoginType类型的参数，表示指定的登录类型，其中1为Facebook，2为Google。 |

### logout

登出指定的第三方登录方式。

Cocos2dx:

```cpp
void logout(LoginType type)
```

Unity:

```csharp
public static void Logout(ThirdPartyType thirdPartyType)
```

#### 返回值

无

#### 参数值

| 参数名  | 参数描述                                              |
| ---- | ------------------------------------------------- |
| type | 一个LoginType类型的参数，表示指定的登录类型，其中1为Facebook，2为Google。 |
