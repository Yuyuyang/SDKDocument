---
title: "方法详情"
weight: 20
---
# 方法详情

## 公开方法详情

### getUserPseudoId()

获取Firebase SDK生成的伪用户id。

**Cocos2dx:**

```cpp
std::string getUserPseudoId()
```

**Unity:**

```csharp
public static string GetUserPseudoId()
```

#### 返回值

一个string值，表示此设备的伪用户id。

#### 参数值

无

### setUserProperty

设置Firebase SDK中的用户属性

Cocos2dx:

```cpp
void setUserProperty(const std::string& userPropertyKey, const std::string& userPropertyValue)
```

Unity:

```csharp
public static void SetUserProperty(string userPropertyKey, string userPropertyValue)
```

#### 返回值

无

#### 参数值

| 参数名               | 参数描述              |
| ----------------- | ----------------- |
| userPropertyKey   | 一个string值，表示用户参数名 |
| userPropertyValue | 一个string值，表示用户参数值 |

### logEvent

上传Firebase无参数事件。事件名应该满足以下链接中的规则：

{% embed url="https://support.google.com/analytics/answer/9267744?sjid=15456244386350553730-AP" %}

Cocos2dx:

```cpp
void logEvent(const std::string& eventName)
```

Unity:

```csharp
public static void LogEvent(string eventName)
```

#### 返回值

无

#### 参数值

| 参数名       | 参数描述             |
| --------- | ---------------- |
| eventName | 一个string值，表示事件名。 |

### logEvent

上传Firebase自定义参数事件。事件名应该满足上述链接中的规则。

Cocos2dx:

```cpp
void logEvent(const std::string& eventName, const std::vector<FirebaseEventParam>& parameterValues)
```

Unity:

```csharp
public static void LogEvent(string eventName, Dictionary<string, object> parameters)
```

#### 返回值

无

#### 参数值

| 参数名                        | 参数描述                                   |
| -------------------------- | -------------------------------------- |
| eventName                  | 一个string值，表示事件名                        |
| parameterValues/parameters | 一个自定义的动态数组容器/一个Dictionary对象，表示该事件使用的参数 |

### setRemoteConfigUpdateCallback

设置RemoteData Config更新完成后执行的回调。

Cocos2dx:

```cpp
void setRemoteConfigUpdateCallback(const FirebaseSdkBoolParamCallback& callback = nullptr)
```

Unity:

<pre class="language-csharp"><code class="lang-csharp"><strong>public static void SetRemoteConfigUpdateCallback(GameSdkBoolParamVoidCallback callback = null)
</strong></code></pre>

返回值

无

参数值

| 参数名      | 参数描述                                                                        |
| -------- | --------------------------------------------------------------------------- |
| callback | 一个(bool)类型的回调函数，表示RemoteData Config更新完成后执行的回调，其中的bool类型参数表示是否和远端服务器成功进行数据同步 |

### getRemoteConfigUpdateStatus

获取RemoteData Config的更新情况

**Cocos2dx:**

```cpp
bool getRemoteConfigUpdateStatus()
```

**Unity:**&#x20;

```csharp
public static bool GetRemoteConfigUpdateStatus()
```

#### 返回值

一个bool值，表示RemoteData Config是否已经进行了更新

#### 参数值

无

### getIntRemoteConfig

使用Remote Config获取int类型的数据

Cocos2dx:

```cpp
int getIntRemoteConfig(const std::string& key)
```

Unity:

```csharp
public static int GetIntRemoteConfig(string key)
```

#### 返回值

一个int值，表示要获取的值。

#### 参数值

<table><thead><tr><th width="247">参数名</th><th>参数描述</th></tr></thead><tbody><tr><td>key</td><td>一个string值，表示要获取的键名</td></tr></tbody></table>

### getStringRemoteConfig

使用Remote Config获取string类型的数据

Cocos2dx:

```cpp
std::string getStringRemoteConfig(const std::string& key);
```

Unity:

```csharp
public static string GetStringRemoteConfig(string key)
```

#### 返回值

一个string值，表示要获取的值。

#### 参数值

<table><thead><tr><th width="247">参数名</th><th>参数描述</th></tr></thead><tbody><tr><td>key</td><td>一个string值，表示要获取的键名</td></tr></tbody></table>

### getDoubleRemoteConfig

使用Remote Config获取double类型的数据

Cocos2dx:

```cpp
double getDoubleRemoteConfig(const std::string& key)
```

Unity:

```csharp
public static double GetDoubleRemoteConfig(string key)
```

#### 返回值

一个double值，表示要获取的值。

#### 参数值

<table><thead><tr><th width="247">参数名</th><th>参数描述</th></tr></thead><tbody><tr><td>key</td><td>一个string值，表示要获取的键名</td></tr></tbody></table>

### getBoolRemoteConfig

使用Remote Config获取bool类型的数据

Cocos2dx:

```cpp
bool getBoolRemoteConfig(const std::string &key);
```

Unity:

```csharp
public static bool GetBoolRemoteConfig(string key)
```

#### 返回值

一个bool值，表示要获取的值。

#### 参数值

<table><thead><tr><th width="247">参数名</th><th>参数描述</th></tr></thead><tbody><tr><td>key</td><td>一个string值，表示要获取的键名</td></tr></tbody></table>
