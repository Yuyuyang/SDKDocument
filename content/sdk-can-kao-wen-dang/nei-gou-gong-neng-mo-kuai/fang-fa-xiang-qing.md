---
title: "方法详情"
weight: 15
---
# 方法详情

## 公开方法详情

### isReady

判断SDK是否已经与GooglePlay建立连接，准备就绪。

**Cocos2dx:**

```cpp
bool isReady();
```

**Unity:**

```csharp
public static bool IsReady()
```

#### 返回值

一个bool值，为true时表示SDK已经与GooglePlay建立了连接，你可以进行购买；为false时表示SDK尚未与GooglePlay建立连接，你需要在购买前首先建立连接。

#### 参数值

无

### setProductIds

设置消耗型商品、非消耗型商品和订阅类商品的产品id。

**Cocos2dx:**

```cpp
void setProductIds(const std::vector<std::string>& consumeIds, const std::vector<std::string>& nonConsumeIds , const std::vector<std::string>& subscribeIds)
```

**Unity:**

```csharp
public static void SetProductIds(HashSet<string> consumeIds, HashSet<string> nonConsumeIds, HashSet<string> subscribeIds)
```

#### 返回值

无

#### 参数值

| 参数名称          | 参数描述                          |
| ------------- | ----------------------------- |
| consumeIds    | 一个字符串数组/哈希集合变量，表示要设置的消耗型商品id  |
| nonConsumeIds | 一个字符串数组/哈希集合变量，表示要设置的非消耗型商品id |
| subscribeIds  | 一个字符串数组/哈希集合变量，表示要设置的订阅类商品id  |

### queryInappProductDetails

查询应用内商品的详细信息。在进行进一步操作前，你应该使用此方法从GooglePlay获取商品详情信息。

Cocos2dx:

```cpp
void queryInappProductDetails(const BillingSdkNoParamCallback& successCallback = nullptr, const BillingSdkIntParamCallback& failCallback = nullptr)
```

Unity:

```csharp
public static void QueryInappProductDetails(GameSdkNoneParamVoidCallback successCallback, GameSdkIntParamVoidCallback failCallback)
```

#### 返回值

无

#### 参数值

| 参数名称            | 参数描述                                                                                                                                                                                                                                                                      |
| --------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| successCallback | 一个预先定义的无参数函数，表示查询应用内商品成功后要执行的回调                                                                                                                                                                                                                                           |
| failCallback    | 一个预先定义的(int)函数，表示查询应用内商品失败后要执行的回调。其中的int参数表示错误代码，你可以参考：[https://developer.android.com/reference/com/android/billingclient/api/BillingClient.BillingResponseCode](https://developer.android.com/reference/com/android/billingclient/api/BillingClient.BillingResponseCode) |

### querySubsProductDetails

查询应用内订阅的详细信息。在进一步操作前，你应该使用此方法从GooglePlay获取订阅详情信息。

**Cocos2dx:**

```cpp
void querySubsProductDetails(const BillingSdkNoParamCallback& successCallback = nullptr, const BillingSdkIntParamCallback& failCallback = nullptr)
```

**Unity:**

```csharp
 public static void QuerySubsProductDetails(GameSdkNoneParamVoidCallback successCallback, GameSdkIntParamVoidCallback failCallback)
```

#### 返回值

无

#### 参数值

| 参数名称            | 参数描述                                                                                                                                                                                                                                                                      |
| --------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| successCallback | 一个预先定义的无参数函数，表示查询应用内订阅成功后要执行的回调                                                                                                                                                                                                                                           |
| failCallback    | 一个预先定义的(int)函数，表示查询应用内订阅失败后要执行的回调。其中的int参数表示错误代码，你可以参考：[https://developer.android.com/reference/com/android/billingclient/api/BillingClient.BillingResponseCode](https://developer.android.com/reference/com/android/billingclient/api/BillingClient.BillingResponseCode) |

### restoreInappPurchase

恢复应用内的商品购买

**Cocos2dx:**

```cpp
void restoreInappPurchase(const BillingSdkStringAndStringsParamsCallback& successCallback = nullptr, const BillingSdkStringAndIntParamsCallback& failCallback = nullptr)
```

**Unity:**

```csharp
public static void RestoreInappPurchase(GameSdkStringStringParamVoidCallback successCallback, GameSdkStringIntParamVoidCallback failCallback)
```

#### 返回值

无

#### 参数值

| 参数名称            | 参数描述                                                                                                                                                                                                                                                                                                                                            |
| --------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| successCallback | <p>一个预先定义的(string,string)函数，表示恢复购买成功后要执行的回调。其中的<br>1. 第一个string参数表示恢复购买成功的商品id。<br>2. 第二个string参数表示恢复购买成功的商品对应的订单id</p>                                                                                                                                                                                                                         |
| failCallback    | <p>一个预先定义的(string,int)函数，表示恢复购买失败后要执行的回调。其中的</p><ol><li>string参数表示恢复购买失败的商品id</li><li>int参数表示错误代码，你可以参考：<a href="https://developer.android.com/reference/com/android/billingclient/api/BillingClient.BillingResponseCode">https://developer.android.com/reference/com/android/billingclient/api/BillingClient.BillingResponseCode</a></li></ol> |

### restoreSubsPurchase

恢复应用内的订阅购买

Cocos2dx:

```cpp
void restoreSubsPurchase(const BillingSdkStringAndStringsParamsCallback& successCallback = nullptr, const BillingSdkStringAndIntParamsCallback& failCallback = nullptr)
```

Unity:

```csharp
public static void RestoreSubsPurchase(GameSdkStringStringParamVoidCallback successCallback, GameSdkStringIntParamVoidCallback failCallback)
```

返回值

无

参数值

| 参数名称            | 参数描述                                                                                                                                                                                                                                                                                                                                             |
| --------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| successCallback | <p>一个预先定义的(string,string)函数，表示恢复购买成功后要执行的回调。其中的<br>1. 第一个string参数表示恢复购买成功的商品id。<br>2. 第二个string参数表示恢复购买成功的商品对应的订单id</p>                                                                                                                                                                                                                          |
| failCallback    | <p>一个预先定义的(string,int)函数，表示恢复购买失败后要执行的回调。其中的</p><ol><li>string参数表示恢复购买的订阅类商品id</li><li>int参数表示错误代码，你可以参考：<a href="https://developer.android.com/reference/com/android/billingclient/api/BillingClient.BillingResponseCode">https://developer.android.com/reference/com/android/billingclient/api/BillingClient.BillingResponseCode</a></li></ol> |

### purchase

购买某个商品

Cocos2dx:

```cpp
void purchase(const std::string& productId, const BillingSdkStringAndStringsParamsCallback& successCallback = nullptr, const BillingSdkStringAndIntParamsCallback& failCallback = nullptr)
```

Unity:

```csharp
public static void Purchase(string productId, GameSdkStringStringParamVoidCallback successCallback, GameSdkStringIntParamVoidCallback failCallback)
```

#### 返回值

无

#### 参数值&#x20;

| 参数名称            | 参数描述                                                                                                                                                                                                                                                                                                                                 |
| --------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| productId       | 一个string值，表示要购买的商品id                                                                                                                                                                                                                                                                                                                 |
| successCallback | <p>一个预先定义的(string,string)函数，表示购买成功后要执行的回调。其中的<br>1. 第一个string参数表示购买成功的商品id。<br>2. 第二个string参数表示购买成功的商品对应的订单id</p>                                                                                                                                                                                                                    |
| failCallback    | <p>一个(string,int)函数，表示购买成功后要执行的回调。其中的</p><ol><li>string参数表示购买的商品id</li><li>int参数表示错误代码，你可以参考：<a href="https://developer.android.com/reference/com/android/billingclient/api/BillingClient.BillingResponseCode">https://developer.android.com/reference/com/android/billingclient/api/BillingClient.BillingResponseCode</a></li></ol> |

### consume

消耗某个商品

**Cocos2dx:**

```cpp
void consume(const std::string& productId, const BillingSdkStringParamCallback& successCallback = nullptr, const BillingSdkStringAndIntParamsCallback& failCallback = nullptr)
```

**Unity:**

```csharp
public static void Consume(string productId, GameSdkStringParamVoidCallback successCallback, GameSdkStringIntParamVoidCallback failCallback)
```

#### 返回值

无

#### 参数值

| 参数名称            | 参数描述                                                                                                                                                                                                                                                                                                                                 |
| --------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| productId       | 一个string值，表示要购买的商品id                                                                                                                                                                                                                                                                                                                 |
| successCallback | 一个(string)函数，表示购买成功后要执行的回调。其中的string参数表示购买成功的商品id。                                                                                                                                                                                                                                                                                   |
| failCallback    | <p>一个(string,int)函数，表示购买成功后要执行的回调。其中的</p><ol><li>string参数表示购买的商品id</li><li>int参数表示错误代码，你可以参考：<a href="https://developer.android.com/reference/com/android/billingclient/api/BillingClient.BillingResponseCode">https://developer.android.com/reference/com/android/billingclient/api/BillingClient.BillingResponseCode</a></li></ol> |

### getSubscribeExpiresTimeInMillis

获取订阅类商品的过期时间(毫秒)

**Cocos2dx:**

```cpp
long getSubscribeExpiresTimeInMillis(const std::string& productId)
```

**Unity:**

```csharp
public static long GetSubscribeExpiresTimeInMillis(string productId)
```

#### 返回值

一个long值，表示你要获取的订阅类商品的过期时间

#### 参数值

| 参数名称      | 参数描述                        |
| --------- | --------------------------- |
| productId | 一个string值，表示要获取过期时间的订阅类商品id |

### getDescription

获取指定商品的对应描述

**Cocos2dx:**

```cpp
std::string getDescription(const std::string& productId)
```

**Unity:**

```csharp
public static string GetDescription(string productId)
```

#### 返回值

一个string值，表示你要获取的指定商品的描述字符串

#### 参数值

| 参数名称      | 参数描述                   |
| --------- | ---------------------- |
| productId | 一个string值，表示要获取描述的商品id |

### getLocalPrice

获取商品id的本地价格字符串

Cocos2dx:

```cpp
std::string getLocalPrice(const std::string& productId, bool needSymbol)
```

Unity:

```csharp
public static string GetLocalPrice(string productId, bool needSymbol)
```

#### 返回值

一个string值，表示你要获取的指定商品的本地价格字符串

#### 参数值

| 参数名称       | 参数描述                                                |
| ---------- | --------------------------------------------------- |
| productId  | 一个string值，表示要获取本地价格字符串的商品id                         |
| needSymbol | 一个bool值，表示是否需要货币符号。为true时返回的字符串附带货币符号，否则仅为数字格式的字符串。 |

### getCurrencyCode

获取用户的三位本地货币代码，在获取商品详情后使用

Cocos2dx:

```cpp
std::string getCurrencyCode()
```

Unity:

```csharp
public static string GetCurrencyCode()
```

#### 返回值

一个string值，表示用户的三位本地货币代码，符合ISO 4217标准。

#### 参数值

无
