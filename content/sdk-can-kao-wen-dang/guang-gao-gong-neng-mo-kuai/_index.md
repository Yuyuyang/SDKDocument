---
title: "广告功能模块"
weight: 7
description: 广告功能模块提供广告的加载和展示功能。
---
# 广告功能模块

广告功能模块支持如下两种GameSDK功能库，以提供不同的广告聚合支持：

<table><thead><tr><th width="135">功能库</th><th>Gradle依赖项</th><th width="104">最新版本</th><th>说明</th></tr></thead><tbody><tr><td>Admob Ads</td><td>com.shxysoft.gamesdk:gamesdk-ads-admobadapter</td><td>2.2.0</td><td>提供Admob广告聚合支持</td></tr><tr><td>Max Ads</td><td>com.shxysoft.gamesdk:gamesdk-ads-maxadapter</td><td>1.2.0</td><td>提供Max广告聚合支持</td></tr><tr><td>Admob Waterfall Ads 4.0</td><td>com.shxysoft.gamesdk:gamesdk-ads-admobwaterfalladapter</td><td>1.1.3</td><td>提供Admob自定义瀑布流广告聚合支持</td></tr></tbody></table>

{{< hint type="info" >}}
本广告功能模块对应的方法类为 com.shxysoft.gamesdk.core.ad.AdSdk&#x20;
{{< /hint >}}

## 初始化

### init

{{< hint type="info" >}}
此方法适用于Admob Ads和Max Ads，不适用于Admob Waterfall Ads
{{< /hint >}}

初始化Ad SDK。推荐在Java的Activity类中的onCreate()方法中进行调用。

Ad SDK目前使用如下逻辑进行debug控制：

1. debug模式为true，广告id替换为测试广告id，不显示Ad Inspector；
2. debug模式为false，对于符合testSignatureSHA1中传入的签名的包体，自动将当前设备添加为测试设备，并且显示Ad Inspector。

```java
public static void init(Activity activity, String rewardAdId, String fullAdId, String bannerAdId, String openAdId, boolean isDebug, String[] testSignatureSHA1)
```

对于Unity，你可以使用如下方法进行调用：

```csharp
public static void InitAdSDK(string rewardedAdId, string fullAdId, string bannerAdId, string openAdId, bool isDebug, string[] testSignatureSHA1List)
```

#### **返回值**

无

#### **参数值**

| 参数名               | 含义                                              |
| ----------------- | ----------------------------------------------- |
| activity          | Activity                                        |
| rewardAdId        | 一个String值，表示激励广告Id。                             |
| fullAdId          | 一个String值，表示全屏广告Id。                             |
| bannerAdId        | 一个String值，表示横屏广告Id。                             |
| openAdId          | 一个String值，表示开屏广告Id。                             |
| isDebug           | 一个boolean值，表示是否开启Debug模式。                       |
| testSignatureSHA1 | 一个String数组，表示测试包的SHA1签名值。此参数仅在isDebug为false时生效。 |

### init

{{< hint type="info" >}}
此方法适用于Admob Waterfall Ads，不适用于Admob Ads和Max Ads
{{< /hint >}}

初始化Ad SDK。推荐在Java的Activity类中的onCreate()方法中进行调用。

Ad SDK目前使用如下逻辑进行debug控制：对于符合testSignatureSHA1中传入的签名的包体，自动将当前设备添加为测试设备，并且显示Ad Inspector。

```java
public static void init(Activity activity,
                        String rewardedAdGuaranteedIdHigh,
                        String rewardedAdGuaranteedIdLow,
                        String fullAdGuaranteedIdHigh,
                        String fullAdGuaranteedIdLow,
                        String bannerAdId,
                        String[] testSignatureSHA1)
```

#### 返回值

无

#### 参数值

| 参数名                        | 含义                       |
| -------------------------- | ------------------------ |
| activity                   | Activity                 |
| rewardedAdGuaranteedIdHigh | 一个String值，表示激励广告的高位保底Id。 |
| rewardedAdGuaranteedIdLow  | 一个String值，表示激励广告的低位保底Id。 |
| fullAdGuaranteedIdHigh     | 一个String值，表示插屏广告的高位保底Id。 |
| fullAdGuaranteedIdLow      | 一个String值，表示插屏广告的低位保底Id。 |
| bannerAdId                 | 一个String值，表示横屏广告的Id      |
| testSignatureSHA1          | 一个String数组，表示测试包的SHA1签名值 |



## 公开方法

| 方法类型    | 方法详情                                                       |
| ------- | ---------------------------------------------------------- |
| void    | <p>initAds<br>完成广告的初始化。请在收到此方法的执行回调后再执行广告功能模块的其他方法。</p>    |
| void    | <p>setAmazonAdId<br>初始化Amazon Ad SDK。此方法仅在你使用Max聚合时生效。</p> |
| boolean | <p>hasInitedAds<br>判断广告初始化是否完成。</p>                        |
| String  | <p>getSignatureSHA1<br>获取当前包的SHA1签名值。</p>                  |
| void    | <p>setRemoveAdMode<br>设置移除广告的模式</p>                        |
| bool    | <p>getRemoveAdMode<br>获取移除广告的模式</p>                        |

### 激励广告方法

| 方法类型    | 方法详情                                                |
| ------- | --------------------------------------------------- |
| void    | <p>loadRewardAd<br>加载激励广告。此方法会执行对应的加载成功/加载失败回调。</p> |
| boolean | <p>isRewardAdLoaded<br>判断激励广告是否已经加载。</p>            |
| void    | <p>showRewardAd<br>展示激励广告。此方法会执行对应的展示成功/展示失败回调。</p> |

### 全屏广告方法

| 方法类型 | 方法详情                                              |
| ---- | ------------------------------------------------- |
| void | <p>loadFullAd<br>加载全屏广告。此方法会执行对应的加载成功/加载失败回调。</p> |
| bool | <p>isFullAdLoaded<br>判断全屏广告是否已经加载</p>             |
| void | <p>showFullAd<br>展示全屏广告。此方法会执行对应的展示成功/展示失败回调。</p> |

### 横屏广告方法

| 方法类型  | 方法详情                                      |
| ----- | ----------------------------------------- |
| void  | <p>loadBannerAd<br>加载横屏广告</p>             |
| bool  | <p>isBannerAdLoaded<br>判断横屏广告是否已经加载</p>   |
| void  | <p>showBannerAd<br>设置横屏广告的展示状态</p>        |
| bool  | <p>isBannerAdVisible<br>判断横屏广告是否为显示状态</p> |
| float | <p>getBannerAdHeight<br>获得横屏广告的高度</p>     |
| void  | <p>removeBannerAd<br>移除横屏广告</p>           |

### 开屏广告方法

| 方法类型 | 方法详情                                                                      |
| ---- | ------------------------------------------------------------------------- |
| void | <p>loadOpenAd<br>加载开屏广告。此方法会执行对应的加载成功/加载失败回调。对Admob Waterfall Ads 无效。</p> |
| bool | <p>isOpenAdLoaded<br>判断横屏广告是否已经加载</p>                                     |
| void | <p>showOpenAd<br>展示全屏广告。此方法会执行对应的展示回调</p>                                 |