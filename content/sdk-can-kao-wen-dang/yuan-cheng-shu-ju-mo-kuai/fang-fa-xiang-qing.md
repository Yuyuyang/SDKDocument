---
title: "方法详情"
weight: 31
---
# 方法详情

## 方法详情

### postUserData

上传用户的数据到远端服务器。

**Cocos2dx:**

```cpp
void postUserData(RemoteDataSdkNoParamCallback callback, const std::string& uid, const std::string& userData, const std::string &properties, const RankData& rankData );
```

**Unity:**

```csharp
public static void PostUserData(GameSdkNoneParamVoidCallback callback, string uid, string data, string properties, string name, string avatar, Dictionary<string, string> rankparams)
```

#### 返回值

无

#### 参数值

<table><thead><tr><th>参数名</th><th>参数描述</th></tr></thead><tbody><tr><td>callback</td><td>一个 无参数的函数，用于上传用户数据完成后的回调</td></tr><tr><td>uid</td><td>一个string值，表示该用户的uid值。如果是首次上传或删除后首次上传，该用户尚未被分配uid，应上传""。</td></tr><tr><td>userData/data</td><td>一个string值，表示你要存储的用户数据字符串。</td></tr><tr><td>properties</td><td>一个string值，格式为一个json字符串。表示该用户的个人属性。</td></tr><tr><td>rankData</td><td><p>一个自定义的RankData结构体，用于存储用户的昵称、头像和排名需要的数据。仅Cocos2dx版本使用，其结构定义为：</p><pre class="language-cpp"><code class="lang-cpp">struct RankData {
    std::map&#x3C;std::string, std::string> ranks;
    std::string avatar = "";
    std::string name = "";
};
</code></pre></td></tr><tr><td>name</td><td>一个string值，表示用户的昵称。仅Unity版本使用。</td></tr><tr><td>avatar</td><td>一个string值，表示用户的头像。仅Unity版本使用</td></tr><tr><td>rankparams</td><td>一个dictionary对象，表示进行排序时使用的参数</td></tr></tbody></table>

### getUserDataByUid

使用uid从远端获取用户数据。

**Cocos2dx:**

```cpp
void getUserDataByUid(RemoteDataSdkNoParamCallback callback, RemoteDataSdkIntParamCallback failedCallback, const std::string& uid);
```

**Unity:**

```csharp
public static void GetUserDataByUid(GameSdkNoneParamVoidCallback callback, GameSdkIntParamVoidCallback failedCallback, string uid)
```

#### 返回值

无

#### 参数值

| 参数名            | 参数描述                                          |
| -------------- | --------------------------------------------- |
| callback       | 一个无参数函数，用于获取用户数据完成后的回调                        |
| failedCallback | 一个(int)类型的回调函数，用于表示获取用户数据失败时的回调。其中的int表示错误代码。 |
| uid            | 一个string值，表示你要获取的用户的uid值。                     |

### getUserDataByOpenId

使用指定登录方式的OpenId从远端获取用户数据。

**Cocos2dx:**

```cpp
void getUserDataByOpenId(RemoteDataSdkNoParamCallback callback, RemoteDataSdkIntParamCallback failedCallback,  LoginType loginType, const std::string& openId)
```

**Unity:**

```csharp
public static void GetUserDataByOpenId(GameSdkNoneParamVoidCallback callback, GameSdkIntParamVoidCallback failedCallback, int loginType, string openId)
```

#### 返回值

无

#### 参数值

| 参数名            | 参数描述                                               |
| -------------- | -------------------------------------------------- |
| callback       | 一个无参数函数，用于获取用户数据完成后的回调                             |
| failedCallback | 一个(int)类型的回调函数，用于表示获取用户数据失败时的回调。其中的int表示错误代码。      |
| loginType      | 一个LoginType类型的参数，表示所指定的登录方式。其中1为Facebook，2为google。 |
| openId         | 一个string值，表示你要获取的用户在这种登陆方式下的openId。                |

### getRankData

获取排名数据。

**Cocos2dx:**

```cpp
void getRankData(RemoteDataSdkStringParamCallback callback, RemoteDataSdkIntParamCallback failedCallback, int page, int pageSize, bool isLocal)
```

**Unity:**

```csharp
public static void GetRankData(GameSdkStringParamVoidCallback callback, GameSdkIntParamVoidCallback failedcallback, int page, int pageSize, bool isLocal)
```

#### 返回值

无

#### 参数值

| 参数名            | 参数描述                                          |
| -------------- | --------------------------------------------- |
| callback       | 一个 (string)类型的回调函数，用于获取用户数据完成后的回调             |
| failedCallback | 一个(int)类型的回调函数，用于表示获取用户数据失败时的回调。其中的int表示错误代码。 |
| page           | 一个int值，表示要获取的页数。                              |
| pageSize       | 一个int值，表示每页需要包含多少排名数据。                        |
| isLocal        | 一个bool值，表示是否是本地榜单                             |

### getEventStatus

获取活动详情。

**Cocos2dx:**

```cpp
void getEventStatus(RemoteDataSdkStringParamCallback callback, RemoteDataSdkIntParamCallback failedCallback)
```

**Unity:**

```csharp
public static void GetEventStatus(GameSdkStringParamVoidCallback callback, GameSdkIntParamVoidCallback failedcallback)
```

#### 返回值

无

#### 参数值

| 参数名            | 参数描述                                          |
| -------------- | --------------------------------------------- |
| callback       | 一个(string)类型的回调函数，用于获取用户数据完成后的回调。             |
| failedCallback | 一个(int)类型的回调函数，用于表示获取用户数据失败时的回调。其中的int表示错误代码。 |

### getUid

从服务器返回的数据中获取用户的的Uid。你需要在从服务器获取用户数据后调用此方法。

**Cocos2dx:**

```cpp
std::string getUid()
```

**Unity:**

```csharp
public static string GetUid()
```

#### 返回值

一个string值，表示当前用户在服务器上的Uid。

#### 参数值

无

### getOpenId

从服务器返回的数据中获取用户指定登陆方式的OpenId。你需要在从服务器获取用户数据后调用此方法。

**Cocos2dx:**

```cpp
std::string getOpenId(LoginType loginType)
```

**Unity:**

```csharp
public static string GetOpenId(int loginType)
```

#### 返回值

一个string值，表示当前用户的指定登陆方式的OpenId。

#### 参数值

| 参数名       | 参数描述                                                     |
| --------- | -------------------------------------------------------- |
| loginType | 一个LoginType类型的参数，表示要获取OpenId的登录方式。其中1为Facebook，2为Google。 |

### getIntValue

从服务器返回的数据中获取Int值。你需要在从服务器获取用户数据后调用此方法。

Cocos2dx:

```cpp
int getIntValue(const std::string& key)
```

Unity:

```csharp
public static int GetIntValue(string key)
```

#### 返回值

一个int值，表示要获取的值

#### 参数值

| 参数名 | 参数描述                       |
| --- | -------------------------- |
| key | 一个string类型的参数，表示要获取的值对应的键。 |

### getLongValue

从服务器返回的数据中获取long值。你需要在从服务器获取用户数据后调用此方法。

**Cocos2dx:**

```cpp
long getLongValue(const std::string& key)
```

**Unity:**

```csharp
public static long GetLongValue(string key)
```

#### 返回值

一个long值，表示要获取的值

#### 参数值

| 参数名 | 参数描述                       |
| --- | -------------------------- |
| key | 一个string类型的参数，表示要获取的值对应的键。 |

### getDoubleValue

从服务器返回的数据中获取double值。你需要在从服务器获取用户数据后调用此方法。

**Cocos2dx:**

```cpp
double getDoubleValue(const std::string& key)
```

**Unity:**

```csharp
public static double GetDoubleValue(string key)
```

#### 返回值

一个double值，表示要获取的值

#### 参数值

| 参数名 | 参数描述                       |
| --- | -------------------------- |
| key | 一个string类型的参数，表示要获取的值对应的键。 |

### getBoolValue

从服务器返回的数据中获取bool值。你需要在从服务器获取用户数据后调用此方法。

**Cocos2dx:**

```cpp
bool getBoolValue(const std::string& key)
```

**Unity:**

```csharp
public static bool GetBoolValue(string key)
```

#### 返回值

一个bool值，表示要获取的值

#### 参数值

| 参数名 | 参数描述                       |
| --- | -------------------------- |
| key | 一个string类型的参数，表示要获取的值对应的键。 |

### getStringValue

从服务器返回的数据中获取string值。你需要在从服务器获取用户数据后调用此方法。

**Cocos2dx:**

```cpp
std::string getStringValue(const std::string& key)
```

**Unity:**

```csharp
public static string GetStringValue(string key)
```

#### 返回值

一个string值，表示要获取的值

#### 参数值

| 参数名 | 参数描述                       |
| --- | -------------------------- |
| key | 一个string类型的参数，表示要获取的值对应的键。 |

### getProperty

从服务器返回的数据中的property中获取某个string值。你需要在从服务器获取用户数据后调用此方法。

**Cocos2dx:**

```cpp
std::string getProperty(const std::string& key)
```

**Unity:**

```csharp
public static string GetProperty(string key)
```

#### 返回值

一个string值，表示要获取的property属性。

#### 参数值

| 参数名 | 参数描述                       |
| --- | -------------------------- |
| key | 一个string类型的参数，表示要获取的值对应的键。 |

### deleteUserData

从服务器删除指定Uid的所有数据。

**Cocos2dx:**

```cpp
void deleteUserData(RemoteDataSdkNoParamCallback callback, RemoteDataSdkIntParamCallback failedCallback, const std::string& uid)
```

**Unity:**

```csharp
public static void DeleteUserData(GameSdkNoneParamVoidCallback callback, GameSdkIntParamVoidCallback failedcallback, string uid)
```

#### 返回值

无

#### 参数值

| 参数名            | 参数描述                                        |
| -------------- | ------------------------------------------- |
| callback       | 一个无参数的回调，用于获取用户数据完成后的回调                     |
| failedCallback | 一个(int)参数的回调，用于表示获取用户数据失败时的回调。其中的int表示错误代码。 |
| uid            | 一个string值，表示要删除的uid                         |
