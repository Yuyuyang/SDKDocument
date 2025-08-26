---
title: "依赖说明"
weight: 38
---
# 依赖说明

## DK之间的依赖关系

Base SDK 为 AdMob SDK、Billing SDK、Firebase SDK和GDPR SDK提供了本地存储和向游戏引擎进行回调的能力，因此在引入上述SDK前您需要引入Base SDK。

在AdMob SDK中。我们使用Firebase SDK提供的Taichi方案和Adjust SDK提供的收益上传以进行收益分析，因此在使用AdMob SDK时需要引入并初始化Firebase SDK和Adjust SDK。

<figure><img src=".gitbook/assets/未命名绘图.drawio(2).png" alt=""><figcaption><p>SDK之间的依赖关系图，从A到B的箭头表示A依赖于B</p></figcaption></figure>

## 归因相关

### Adjust

```gradle
implementation 'com.adjust.sdk:adjust-android:4.33.5'
implementation 'com.android.installreferrer:installreferrer:2.2'
implementation 'com.google.android.gms:play-services-ads-identifier:18.0.1'
```

### AppsFlyer

```gradle
implementation  'com.appsflyer:af-android-sdk:6.17.0'
```

### Singular

```gradle
implementation 'com.singular.sdk:singular_sdk:12.6.1'
```

## 广告相关

目前本SDK的广告使用Admob和Applovin Max所提供的服务.

### Admob & Admob waterfall

```gradle
implementation 'com.google.android.gms:play-services-ads:24.4.0'
```

### Applovin Max

此SDK的AppLovin Max已经整合Amazon Ad Source，使用如下依赖：

```gradle
//Applovin MAX
implementation 'com.applovin:applovin-sdk:12.6.1'
// Amazon Ad Source For Max
implementation 'com.applovin.mediation:amazon-tam-adapter:9.10.2.0'
implementation 'com.amazon.android:aps-sdk:9.10.2'
```

## Firebase依赖

目前本SDK使用的Firebase的Bom版本为33.10.0，我们具体使用的依赖如下：

```gradle
implementation platform('com.google.firebase:firebase-bom:33.10.0') //Import the Firebase BoM
implementation 'com.google.firebase:firebase-analytics' //Google Analytics
implementation 'com.google.firebase:firebase-config' //Firebase Remote Config
implementation 'com.google.firebase:firebase-perf'//Firebase Performance Monitoring
```

## Facebook依赖

目前本SDK使用的Facebook版本为16.3.0。

```gradle
implementation 'com.facebook.android:facebook-android-sdk:16.3.0'
```

## Billing依赖

目前本SDK已经接入了GooglePlay结算库（版本：7.1.1），我们具体使用的依赖如下：

```gradle
implementation "com.android.billingclient:billing:7.1.1"
```

## CMP依赖

使用CMP时，需要使用谷歌的UMP依赖以及对sharedpreference的读取能力，我们具体使用的依赖如下：

```gradle
//GDPR CMP
implementation 'com.google.android.ump:user-messaging-platform:3.0.0'
//Preference
implementation "androidx.preference:preference:1.2.1"
```

## Login SDK依赖

使用Login SDK时，我们需要谷歌登录和Facebook对应的依赖，具体如下：

```gradle
//Facebook SDK
implementation 'com.facebook.android:facebook-android-sdk:16.3.0'
//Google Sign-in SDK
implementation "com.google.android.libraries.identity.googleid:googleid:1.1.0"
implementation "androidx.credentials:credentials:1.2.0"
// optional - needed for credentials support from play services, for devices running
// Android 13 and below.
implementation "androidx.credentials:credentials-play-services-auth:1.2.0"
```

## PAD SDK依赖

在PAD SDK中，我们使用的具体依赖如下：

```gradle
implementation "com.google.android.play:asset-delivery:2.2.2"
```
