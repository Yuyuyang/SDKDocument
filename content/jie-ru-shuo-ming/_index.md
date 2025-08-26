---
title: "接入说明"
weight: 3
---
# 接入说明

本SDK使用线上Maven形式进行依赖管理，同时使用BoM进行版本控制。要使用此SDK，首先你应该在你的Gradle文件中指定使用的Maven仓库。

{{< hint type="success" >}}
本SDK需要的最低AGP版本为8.6.0，推荐使用的Google Services插件版本为4.4.3.
{{< /hint >}}

## 第1步：指定Maven仓库

在你的项目级的settings.gradle文件中，添加如下Maven仓库：

```gradle
dependencyResolutionManagement {
    repositoriesMode.set(RepositoriesMode.FAIL_ON_PROJECT_REPOS)
    repositories {
        google()
        mavenCentral()
        ...
        maven { url 'https://maven.aliyun.com/repository/public' }
        maven {
            credentials {
                username 'yourusername'
                password 'yourpassword'
            }
            url 'https://packages.aliyun.com/maven/repository/2098332-release-EeT20f'//生产库
            //url 'https://packages.aliyun.com/maven/repository/2098332-snapshot-VBoGtg'//开发库
        }
        ...
    }
}
```

## 第2步：引入GameSDK依赖

你可以在你的模块级Gradle文件中使用如下代码，添加您需要在应用中使用的游戏SDK的依赖项。我们建议使用GameSdk BoM来实现库版本控制。

```gradle
dependencies {
  // ...

  // 引入GameSdk BoM
  implementation platform("com.shxysoft.gamesdk:gamesdk-bom:3.6.5")

  // 当使用BoM的时候，你不需要引入具体的模块版本

  // 添加GameSDK核心库依赖
  implementation "com.shxysoft.gamesdk:gamesdk-core"
  
  //添加你使用的游戏引擎适配库，如添加Cocos2dx引擎的适配库
  implementation "com.shxysoft.gamesdk:gamesdk-cocos2dxadapter"

  // TODO: 添加其他你需要的GameSDK功能库，具体见下表
  // 举例：添加Max版本广告库和Max版本CMP库
  implementation "com.shxysoft.gamesdk:gamesdk-ads-maxadapter"
  implementation "com.shxysoft.gamesdk:gamesdk-cmp-maxadapter"
}
```

## 第3步：初始化库文件

你可以根据SDK参考文档的对应模块中的初始化部分，初始化你引入的库文件。假设如下是你的activity文件的onCreat()部分：

```java
//初始化基础功能模块，你总是应该首先初始化这个模块
BaseSdk.init(this);

//初始化其他库文件，如广告功能库
init(this, "", "ca-app-pub-3940256099942544/5224354917", "ca-app-pub-3940256099942544/1033173712", "ca-app-pub-3940256099942544/6300978111", "ca-app-pub-3940256099942544/9257395921", true, null);
```

## 第4步：使用对应功能

你可以参考SDK参考文档中，各个模块的方法详情和接入说明部分来使用对应的SDK功能。

## 功能库列表

在使用任何GameSDK功能库前，你应该总是引入Core库。

<table><thead><tr><th width="179">功能库</th><th width="348">Gradle依赖项</th><th>最新版本</th></tr></thead><tbody><tr><td>GameSDK BoM</td><td>com.shxysoft.gamesdk:gamesdk-bom</td><td>3.6.5</td></tr><tr><td>Core</td><td>com.shxysoft.gamesdk:gamesdk-core</td><td>2.5.5</td></tr><tr><td>Admob Ads</td><td>com.shxysoft.gamesdk:gamesdk-ads-admobadapter</td><td>2.2.0</td></tr><tr><td>Admob Waterfall Ads 4.0</td><td>com.shxysoft.gamesdk:gamesdk-ads-admobwaterfalladapter</td><td>1.1.3</td></tr><tr><td>Max Ads</td><td>com.shxysoft.gamesdk:gamesdk-ads-maxadapter</td><td>1.2.0</td></tr><tr><td>Admob CMP</td><td>com.shxysoft.gamesdk:gamesdk-cmp-admobadapter</td><td>2.0.1</td></tr><tr><td>Max CMP</td><td>com.shxysoft.gamesdk:gamesdk-cmp-maxadapter</td><td>1.1.1</td></tr><tr><td>Adjust</td><td>com.shxysoft.gamesdk:gamesdk-attribution-adjustadapter</td><td>1.1.3</td></tr><tr><td>Appsflyer</td><td>com.shxysoft.gamesdk:gamesdk-attribution-appsflyeradapter</td><td>1.2.1</td></tr><tr><td>Singular</td><td>com.shxysoft.gamesdk:gamesdk-attribution-singularadapter</td><td>1.0.6</td></tr><tr><td>Cocos2dx</td><td>com.shxysoft.gamesdk:gamesdk-cocos2dxadapter</td><td>2.2.0</td></tr><tr><td>Axmol</td><td>com.shxysoft.gamesdk:gamesdk-axmoladapter</td><td>1.1.0</td></tr><tr><td>Unity</td><td>com.shxysoft.gamesdk:gamesdk-unityadapter</td><td>2.2.2</td></tr><tr><td>Facebook</td><td>com.shxysoft.gamesdk:gamesdk-facebook</td><td>1.0.0</td></tr><tr><td>Login</td><td>com.shxysoft.gamesdk:gamesdk-login</td><td>1.0.0</td></tr><tr><td>Billing</td><td>com.shxysoft.gamesdk:gamesdk-billing</td><td>1.1.0</td></tr><tr><td>RemoteData</td><td>com.shxysoft.gamesdk:gamesdk-data-remote</td><td>1.0.2</td></tr><tr><td>PAD</td><td>com.shxysoft.gamesdk:gamesdk-pad</td><td>1.0.2</td></tr></tbody></table>

