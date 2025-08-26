---
title: "方法详情"
weight: 23
---
# 方法详情

## 公开方法详情

### setURL

设置隐私条款和使用条款的URL。仅供AppLovin Max使用。

**Cocos2dx:**

```cpp
void setURL(const std::string& privacyPolicyURL, const std::string& termsOfServiceURL); 
```

**Unity:**

```csharp
public static void SetURL(string privacyPolicyURL, string termsOfServiceURL)
```

#### 返回值

无

#### 参数值

| 参数名称              | 参数描述                      |
| ----------------- | ------------------------- |
| privacyPolicyURL  | 一个string类型的值，表示游戏的隐私协议URL |
| termsOfServiceURL | 一个string类型的值，表示游戏的使用条款URL |

### startGDPR

开始GDPR流程。调用此方法以在游戏启动后首次唤起CMP弹窗。

**Cocos2dx:**

```cpp
void startGDPR(GDPRSdkBoolIntParamCallback callback)
```

**Unity:**

```csharp
public static void StartCMP(GameSdkBoolIntParamVoidCallback startCMPFinishedCallback = null)
```

#### 返回值

无

#### 参数值

| 参数名称                               | 参数描述                                                                                                      |
| ---------------------------------- | --------------------------------------------------------------------------------------------------------- |
| callback/startCMPFinishedCallback  | <p>一个(bool, int)类型的函数，表示在GDPR流程完成后的回调。其中<br>1. bool值表示是否完成GDPR流程；<br>2. int值表示在GDPR流程中的错误代码，为0时表示无错误。</p> |

### updateGDPR

更新GDPR流程。调用此方法以允许用户手动唤起CMP弹窗。

**Cocos2dx:**

```cpp
void updateGDPR(GDPRSdkBoolIntParamCallback callback)
```

**Unity:**

```csharp
public static void UpdateCMP(GameSdkBoolIntParamVoidCallback updateCMPFinishedCallback = null)
```

#### 返回值

无

#### 参数值

| 参数名称     | 参数描述                                                                                                      |
| -------- | --------------------------------------------------------------------------------------------------------- |
| callback | <p>一个(bool, int)类型的函数，表示在GDPR流程完成后的回调。其中<br>1. bool值表示是否完成GDPR流程；<br>2. int值表示在GDPR流程中的错误代码，为0时表示无错误。</p> |

### isGDPRCountry

判断用户是否位于需要执行GDPR的国家/地区

Cocos2dx:

```cpp
bool isGDPRCountry()
```

Unity:

```csharp
public static bool IsGDPRCountry()
```

#### 返回值

一个bool值，表示该用户是否位于需要执行GDPR政策的国家/地区

#### 参数值

无

### getAdLevels

获取用户当前的广告等级

**Cocos2dx:**

```cpp
int getAdLevels()
```

**Unity:**

```csharp
public static int GetAdLevels()
```

#### 返回值

一个int值，表示用户当前的广告等级。

* 0：不能加载任何广告。
* 1： 可以加载非个性化广告。
* 2：可以加载个性化广告。

#### 参数值

无
