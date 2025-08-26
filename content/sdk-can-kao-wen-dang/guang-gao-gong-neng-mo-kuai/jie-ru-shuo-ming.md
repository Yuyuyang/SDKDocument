---
title: "接入说明"
weight: 9
---
# 接入说明

当你使用此功能模块时，请根据需要在你的游戏的build.gradle文件中，引入对应的广告依赖。

## Admob Ads使用的广告依赖

如果你使用Admob Ads功能库，请你根据需要选择如下的广告依赖（适配admob 24.4.0）：

{{< hint type="success" >}}
Admob Waterfall Ads 4.0使用同样的依赖库
{{< /hint >}}

```gradle
implementation 'com.google.ads.mediation:facebook:6.20.0.0' // Facebook
implementation 'com.unity3d.ads:unity-ads:4.15.1' // Unity
implementation 'com.google.ads.mediation:unity:4.15.1.0' // Unity
implementation 'com.google.ads.mediation:chartboost:9.8.3.1' // ChartBoost
implementation 'com.google.ads.mediation:applovin:13.3.1.1' // AppLovin
implementation 'com.google.ads.mediation:ironsource:8.10.0.0' // IronSource
implementation 'com.google.ads.mediation:vungle:7.5.0.1' // Vungle (Liftoff)
implementation 'com.google.ads.mediation:mintegral:16.9.71.0' // Mintegral
implementation 'com.google.ads.mediation:pangle:7.3.0.3.0' // Pangle
implementation 'com.google.ads.mediation:inmobi:10.8.3.1'//InMobi
implementation 'com.google.ads.mediation:fyber:8.3.7.0'//DT Exchange
```

如果你使用了Pangle、Mintegral、Chatboost、IronSource广告源，请在项目的settings.gradle中加入如下仓库：

```gradle
dependencyResolutionManagement {
    repositoriesMode.set(RepositoriesMode.FAIL_ON_PROJECT_REPOS)
    repositories {
        google()
        mavenCentral()
        maven { url 'https://artifact.bytedance.com/repository/pangle/' }//Pangle
        maven { url "https://dl-maven-android.mintegral.com/repository/mbridge_android_sdk_oversea" }//Mintegral
        maven { url "https://cboost.jfrog.io/artifactory/chartboost-ads/" }//chartboost
        maven { url "https://android-sdk.is.com" }//ironsource
    }
}
```

## Max Ads使用的广告依赖

如果你使用Max Ads功能库，请你根据需要选择如下的广告依赖：

```gradle
implementation 'com.applovin.mediation:bytedance-adapter:6.2.0.5.1' //Pangle
implementation 'com.applovin.mediation:facebook-adapter:6.16.0.2' //Meta(Facebook)
implementation 'com.applovin.mediation:google-adapter:22.6.0.1' //Admob
implementation 'com.applovin.mediation:google-ad-manager-adapter:22.6.0.1' //Google Ad Manager
implementation 'com.applovin.mediation:ironsource-adapter:8.3.0.0.1' //IronSource
implementation 'com.applovin.mediation:mytarget-adapter:5.22.1.0'//MyTarget
implementation 'com.applovin.mediation:mintegral-adapter:16.8.51.0' //Mintegral
implementation 'com.applovin.mediation:smaato-adapter:22.6.2.0' //Smaato
implementation 'com.applovin.mediation:unityads-adapter:4.12.2.0'//Unity
implementation 'com.applovin.mediation:yandex-adapter:7.4.0.0'//Yandex
implementation 'com.applovin.mediation:bigoads-adapter:4.7.0.0'//BIGO
implementation 'com.applovin.mediation:chartboost-adapter:9.7.0.2'//Chartboost
implementation 'com.google.android.gms:play-services-base:16.1.0'
implementation 'com.applovin.mediation:fyber-adapter:8.3.1.0'//DT Exchange
implementation 'com.applovin.mediation:vungle-adapter:7.4.1.0'//Liftoff
//以下为inmobi使用
implementation 'com.applovin.mediation:inmobi-adapter:10.7.7.0'
implementation 'com.squareup.picasso:picasso:2.71828'
implementation 'androidx.recyclerview:recyclerview:1.1.0'
```

如果你使用了Pangle、Mintegral、Chatboost、Smaato、IronSource广告源，请在项目的settings.gradle中加入如下仓库：

```gradle
dependencyResolutionManagement {
    repositoriesMode.set(RepositoriesMode.FAIL_ON_PROJECT_REPOS)
    repositories {
        google()
        mavenCentral()
        maven { url 'https://artifact.bytedance.com/repository/pangle/' }//Pangle
        maven { url "https://dl-maven-android.mintegral.com/repository/mbridge_android_sdk_oversea" }//Mintegral
        maven { url "https://cboost.jfrog.io/artifactory/chartboost-ads/" }//chartboost
        maven { url "https://android-sdk.is.com" }//ironsource
        maven { url "https://s3.amazonaws.com/smaato-sdk-releases/" }//Smaato
    }
}
```

## 接入测试

### Admob

#### 测试Debug广告

设置init方法中的isDebug为true，此时所有广告id会被替换为测试广告id。

#### 测试正式广告id

设置init方法中的isDebug为false，并且在testSignatureSHA1参数中传入你要测试的包名SHA1值。这个值可以通过在该包的Logcat日志中搜索关键词SHA1获得。

此时你应该可以看到Admob Ad Inspector弹窗，在此弹窗中你可以检查广告源和广告id的接入情况。

### AppLovin Max

设置init方法中的isDebug为true，此时你应该可以看到AppLovin Max的Debug弹窗，你可以在此弹窗中检查广告源的接入和各广告id的接入情况。

{{< hint type="warning" >}}
测试完成后，应用上线前你应该确保init方法的isDebug设置为false。
{{< /hint >}}

### Admob Waterfall 4.0

**测试Debug广告**

{{< hint type="warning" >}}
你应该只在尚未上线的新游戏上使用Debug广告单元进行测试，以保证广告接入正确。
{{< /hint >}}

参考下一节 Admob Waterfall 4.0 接入说明，将RemoteConfig中对应字段下的正式广告id（形似 `ca-app-pub-3940256099942544/1033173712`），以如下规则进行替换：

1. 将所有1开头的广告单元后的广告id，替换为 `ca-app-pub-3940256099942544/1033173712`&#x20;
2. 将所有2开头的广告单元后的广告id，替换为 `ca-app-pub-3940256099942544/2247696115`&#x20;
3. 将所有3开头的广告单元后的广告id，替换为 `ca-app-pub-3940256099942544/5224354917`&#x20;
4. 将所有4开头的广告单元后的广告id，替换为 `ca-app-pub-3940256099942544/2247696110`

**测试正式广告id**

在testSignatureSHA1参数中传入你要测试的包名SHA1值。这个值可以通过在该包的Logcat日志中搜索关键词SHA1获得。

此时你应该可以看到Admob Ad Inspector弹窗，在此弹窗中你可以检查广告源和广告id的接入情况。

## Admob Waterfall 4.0 接入说明

{{< hint type="danger" >}}
本SDK使用的Admob Waterfall实现版本为4.0版本
{{< /hint >}}

{{< hint type="success" >}}
关于如何使用Firebase RemoteConfig，请阅读事件记录模块中的接入说明部分
{{< /hint >}}

Admob Waterfall 使用 Firebase RemoteConfig 来获取瀑布流广告使用的广告序列，你需要在项目的 RemoteConfig 的 remote\_config\_defaults.xml 中加入如下内容：

{{< hint type="warning" >}}
&#x20; 务必填入你的项目所使用的自定义广告瀑布流id值，不要留空！
{{< /hint >}}

```xml
    <entry>
        <key>WaterFallAdIdsInterstitial4</key>
        <value> </value>
    </entry>

    <entry>
        <key>WaterFallAdIdsRewarded4</key>
        <value> </value>
    </entry>

    <entry>
        <key>WaterFallAdIdsBanner4</key>
        <value> </value>
    </entry>
```

## 最佳实践

在接入广告SDK时，请务必参考如下最佳实践做法，以保证你的广告可以按照预期工作：

* **总是在收到initAds的回调后调用广告的加载和展示等方法。**&#x8FD9;种做法可以避免一些ANR，以及保证广告SDK内部逻辑的正确进行。强烈建议你在initAds的回调中加载广告和展示Banner广告。
* **仅调用一次广告加载方法。**&#x5E7F;告SDK内部会自动进行后续广告的加载处理，因此你不需要再次进行广告加载。
* banner广告不需要加载，请直接调用showBannerAd方法，SDK内部会根据showBannerAd中传递的参数在加载成功后自动展示banner广告。
* **Admob Waterfall 模块中，广告加载的回调函数不生效**，因此你不应该在使用此模块时依赖任何广告加载回调。





