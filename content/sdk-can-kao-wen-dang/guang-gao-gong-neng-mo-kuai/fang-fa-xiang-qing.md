---
title: "方法详情"
weight: 8
---
# 方法详情

## 广告SDK通用方法详情

### initAds

初始化广告，在进入游戏后，开始加载广告前调用。

{{< hint type="warning" >}}
&#x20;务必保证其他广告调用方法在收到此方法的回调后执行
{{< /hint >}}

**Cocod2dx:**

```cpp
void initAds(const AdSdkNoParamCallback& initAdsCompleteCallback = nullptr);
```

**Unity:**

```csharp
public static void InitAds(GameSdkNoneParamVoidCallback adInitializedCallback = null)
```

#### 返回值

无

#### 参数值

<table><thead><tr><th width="334">参数名</th><th>参数详情</th></tr></thead><tbody><tr><td>initAdsCompleteCallback/adInitializedCallback </td><td>一个预先定义的无参数回调类型，表示广告初始化完成后的回调。在广告初始化完成后执行此回调</td></tr></tbody></table>

### setAmazonAdId

设置Amazon广告Id。此方法仅对Max广告聚合生效。

**Cocos2dx:**

```cpp
void setAmazonAdId(const std::string& amazonAppId, const std::string& amazonBannerAdId, const std::string& amazonFullAdId, const std::string& amazonRewardedAdId)
```

**Unity:**

```csharp
public static void SetAmazonAdId(String amazonAppId, String amazonBannerAdId, String amazonFullAdId, String amazonRewardedAdId)
```

#### 返回值

无

#### 参数值

| 参数名                | 参数详情                          |
| ------------------ | ----------------------------- |
| amazonAppId        | 一个字符串，表示你的amazon app id。      |
| amazonBannerAdId   | 一个字符串，表示你的amazon banner id。   |
| amazonFullAdId     | 一个字符串，表示你的amazon full id。     |
| amazonRewardedAdId | 一个字符串，表示你的amazon rewarded id。 |

### hasInitAds

判断广告初始化是否已经完成。

**Cocos2dx:**

```csharp
bool hasInitAds()
```

**Unity:**

```csharp
public static bool HasInitedAds()
```

#### 返回值

一个bool值，表示广告是否初始化完成

#### 参数值

无

### setRemoveAdMode

设置去广告模式

**Cocos2dx:**

```cpp
void setRemoveAdMode(bool needRemoveAd)
```

**Unity:**

```csharp
public static void SetRemoveAdMode(bool needRemoveAd)
```

#### 返回值

无

#### 参数值

| 参数名          | 参数详情                 |
| ------------ | -------------------- |
| needRemoveAd | 一个bool类型，表示是否开启去广告模式 |

### getRemoveAdMode

获取当前的去广告模式设置

**Cocos2dx:**

```csharp
bool getRemoveAdMode()
```

**Unity:**

```csharp
public static bool GetRemoveAdMode()
```

#### 返回值

一个bool值，表示是否处于去广告模式

#### 参数值

无

### setPaidEvenCallback

设置广告展示获取收益后的回调方法。

**Cocos2dx:**

```cpp
void setPaidEvenCallback(AdSdkPaidEventCallback paidEventCallback)
```

**Unity:**

```csharp
public static void SetAdPaidCallback(GameSdkAdPaidCallback adPaidCallback)
```

返回值

无

参数值

| 参数名                              | 参数详情                                                    |
| -------------------------------- | ------------------------------------------------------- |
| paidEventCallback/adPaidCallback | 一个(doube,string,string,string)类型的回调函数，表示广告展示获取收益后要执行的回调 |

## 激励广告方法详情

### loadRewardAd

加载激励广告。此方法应该在你收到 initAds 方法的回调后调用，你只需要调用此方法一次。

{{< hint type="warning" >}}
&#x20;对于Admob Waterfall Ads，此方法设置的加载成功/加载失败的回调无效
{{< /hint >}}

**Cocos2dx:**

```cpp
void loadRewardAd(const AdSdkNoParamCallback& rewardedAdLoadCallback = nullptr, const AdSdkIntParamCallback& rewardedAdLoadFailCallback = nullptr)
```

**Unity:**

```csharp
public static void LoadRewardAd(GameSdkNoneParamVoidCallback rewardedAdLoadCallback = null, GameSdkIntParamVoidCallback rewardedAdLoadFailCallback = null)
```

#### 返回值

无

#### 参数值

| 参数名                             | 参数详情                                                |
| ------------------------------- | --------------------------------------------------- |
| rewardedAdLoadCallback          | 一个预先定义的无参数函数，表示激励广告加载成功的回调                          |
| rewarrewardedAdLoadFailCallback | 一个预先定义的(int)函数，表示激励广告加载失败的回调。其中int类型参数表示广告加载失败的错误码。 |

### isRewardAdLoaded

判断激励广告是否加载完成

**Cocos2dx:**

```csharp
bool isRewardAdLoaded()
```

**Unity:**

```csharp
public static bool IsRewardAdLoaded()
```

#### 返回值

一个bool值，表示目前激励广告是否已经加载完成

#### 参数值

无

### showRewardAd

展示激励广告

Cocos2dx:

```cpp
void showRewardAd(const AdSdkNoParamCallback& rewardedAdViewedCallback, const AdSdkNoParamCallback& rewardedAdCancelCallback = nullptr)
```

Unity:

```csharp
public static void ShowRewardAd(GameSdkNoneParamVoidCallback rewardedAdViewedCallback = null, GameSdkNoneParamVoidCallback rewardedAdCanceledCallback = null)
```

#### 返回值

无

#### 参数值

| 参数名                      | 参数详情                       |
| ------------------------ | -------------------------- |
| rewardedAdViewedCallback | 一个预先定义的无参数函数，表示激励广告展示完成的回调 |
| rewardedAdCancelCallback | 一个预先定义的无参数函数，表示激励广告取消展示的回调 |

## 全屏广告方法详情

### loadFullAd

加载全屏广告，此方法应该在你收到 initAds 方法的回调后调用，你只需要调用此方法一次。

{{< hint type="warning" >}}
对于Admob Waterfall Ads，此方法设置的加载成功/加载失败的回调无效
{{< /hint >}}

Cocos2dx:

```cpp
void loadFullAd(const AdSdkNoParamCallback& fullAdLoadSuccessCallback = nullptr, const AdSdkIntParamCallback & fullAdLoadFailCallback = nullptr)
```

Unity:

```csharp
public static void LoadFullAd(GameSdkNoneParamVoidCallback fullAdLoadSuccessCallback = null, GameSdkIntParamVoidCallback fullAdLoadFailCallback = null)
```

#### 返回值

无

#### 参数值

| 参数名                       | 参数详情                                                |
| ------------------------- | --------------------------------------------------- |
| fullAdLoadSuccessCallback | 一个预先定义的无参数函数，表示全屏广告加载成功的回调                          |
| fullAdLoadFailCallback    | 一个预先定义的(int)函数，表示激励广告加载失败的回调。其中int类型参数表示广告加载失败的错误码。 |

### isFullAdLoaded

判断全屏广告是否加载完成

Cocos2dx:

```csharp
bool isFullAdLoaded()
```

Unity:

```csharp
public static bool IsFullAdLoaded()
```

#### 返回值

一个bool值，表示目前全屏广告是否已经加载完成

#### 参数值

无

### showFullAd

展示全屏广告

Cocos2dx:

```cpp
void showFullAd(const AdSdkIntParamCallback& fullAdCloseCallback = nullptr)
```

Unity:

```csharp
public static void ShowFullAd(GameSdkIntParamVoidCallback fullAdClosedCallback = null)
```

#### 返回值

无

#### 参数值

| 参数名                 | 参数详情                                                      |
| ------------------- | --------------------------------------------------------- |
| fullAdCloseCallback | 一个预先定义的(int)函数，表示全屏广告关闭的回调，其中的int参数含义为展示全屏广告的错误代码（0为无错误）。 |

## 横屏广告详情

### loadBannerAd

加载横屏广告。此方法应该在你收到 initAds 方法的回调后调用，你只需要调用此方法一次。

{{< hint type="warning" >}}
此方法将在下个主要版本更新后废弃，请直接调用showBannerAd方法
{{< /hint >}}

{{< hint type="warning" >}}
对于Admob Waterfall Ads，此方法设置的加载成功/加载失败的回调无效
{{< /hint >}}

Cocos2dx:

```cpp
void loadBannerAd(const AdSdkNoParamCallback& bannerLoadCallback = nullptr, const AdSdkIntParamCallback& bannerLoadFailCallback = nullptr)
```

Unity:

```csharp
public static void LoadBannerAd(GameSdkNoneParamVoidCallback bannerAdLoadSuccessCallback = null, GameSdkIntParamVoidCallback bannerAdLoadFailCallback = null)
```

#### 返回值

无

#### 参数值

| 参数名                    | 参数详情                                                 |
| ---------------------- | ---------------------------------------------------- |
| bannerLoadCallback     | 一个预先定义的无参数函数，表示横屏广告加载成功的回调                           |
| bannerLoadFailCallback | 一个预先定义的(int)函数，表示横屏广告加载失败的回调，其中的int参数含义为加载横屏广告的错误代码。 |

### isBannerAdLoaded

判断横屏广告是否已经加载

Cocos2dx:

```cpp
bool isBannerAdLoaded()
```

Unity:

```csharp
public static bool IsBannerLoaded()
```

#### 返回值

一个bool值，表示横屏广告是否加载成功

#### 参数值

无

### showBannerAd

设置是否展示横屏广告

Cocos2dx:

```cpp
void showBannerAd(bool isVisible, const AdSdkNoParamCallback& bannerAdClickedCallback = nullptr, const AdSdkNoParamCallback& bannerAdShownCallback = nullptr)
```

Unity:

```csharp
public static void ShowBannerAd(bool isVisible, GameSdkNoneParamVoidCallback bannerAdClickedCallback = null, GameSdkNoneParamVoidCallback bannerAdShownCallback = null)
```

#### 返回值

无

#### 参数值

| 参数名                     | 参数详情                          |
| ----------------------- | ----------------------------- |
| isVisible               | 一个bool值，表示横屏广告是否可见            |
| bannerAdClickedCallback | 一个预先定义的无参数函数，表示横屏广告点击后的回调     |
| bannerAdShownCallback   | 一个预先定义的无参数函数，表示主动进行横屏广告展示后的回调 |

### isBannerAdVisible

横屏广告是否可见

Cocos2dx:

```cpp
bool isBannerAdVisible()
```

Unity:

```csharp
public static bool IsBannerAdVisible()
```

#### 返回值

一个bool值，表示横屏广告是否可见

#### 参数值

无

### removeBannerAd

移除横屏广告

Cocos2dx:

```cpp
void removeBannerAd()
```

Unity:

```csharp
public static void RemoveBannerAd()
```

#### 返回值

无

#### 参数值

无

### getBannerAdHeight

获取横屏广告的高度

Cocos2dx:

```cpp
float getBannerAdHeight()
```

Unity:

```csharp
public static float GetBannerAdHeight()
```

#### 返回值

一个float值，表示横屏广告的高度

#### 参数值

无

## 开屏广告详情

### loadOpenAd

加载全屏广告

{{< hint type="warning" >}}
对于Admob Waterfall Ads，此方法无效。
{{< /hint >}}

Cocos2dx:

```cpp
void loadOpenAd(const AdSdkNoParamCallback& openAdLoadCallback = nullptr, const AdSdkIntParamCallback& openAdLoadFailCallback = nullptr)
```

Unity:

```csharp
public static void LoadOpenAd(GameSdkNoneParamVoidCallback openAdLoadCallback = null, GameSdkIntParamVoidCallback openAdLoadFailCallback = null)
```

#### 返回值

无

#### 参数值

| 参数名                    | 参数详情                                                |
| ---------------------- | --------------------------------------------------- |
| openAdLoadCallback     | 一个预先定义的无参数函数，表示开屏广告加载成功的回调                          |
| openAdLoadFailCallback | 一个预先定义的(int)函数，表示开屏广告加载失败的回调。其中int类型参数表示广告加载失败的错误码。 |

### isOpenAdLoaded

判断全屏广告是否加载完成

Cocos2dx:

```csharp
bool isOpenAdLoaded()
```

Unity:

```csharp
public static bool IsOpenAdLoaded()
```

#### 返回值

一个bool值，表示目前开屏广告是否已经加载完成

#### 参数值

无

### showOpenAd

展示全屏广告

Cocos2dx:

```cpp
void showFullAd(const AdSdkNoParamCallback& openAdCloseCallback = nullptr)
```

Unity:

```csharp
public static void ShowFullAd(GameSdkNoneParamVoidCallback openAdClosedCallback = null)
```

#### 返回值

无

#### 参数值

| 参数名                  | 参数详情                      |
| -------------------- | ------------------------- |
| openAdClosedCallback | 一个预先定义的无参数函数，表示全屏广告关闭的回调。 |

