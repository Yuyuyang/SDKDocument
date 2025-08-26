---
title: "Unity引擎接入说明"
weight: 5
---
# Unity引擎接入说明

对于unity引擎，我们提供C#文件来方便接入，你可以在如下链接的Unity文件夹中找到对应的接口文件：

{% embed url="https://codeup.aliyun.com/60825629c7972588ac363253/techcenter/GameSdk-Android/tags?tab=release" %}

{{< hint type="success" >}}
在使用 Unity引擎时，你应该引入 Unity Adapter 功能库。&#x20;
{{< /hint >}}

## 从Unity Editor导出Android工程

在Unity Editor中，点击 File-Build Setting，点击Player Settings按钮。在左侧菜单选择Player选项，在右侧找到Other Settings中的Configuration部分，确认Scripting Backend和Target Architectures如下所示：

<figure><img src="../.gitbook/assets/image (12).png" alt=""><figcaption><p>导出设置</p></figcaption></figure>

回到Build Setting界面，切换平台至Android，勾选Export Project选项。点击下方的Export按钮，选择要导出的目录位置。

<figure><img src="../.gitbook/assets/image (13).png" alt=""><figcaption><p>导出为安卓工程</p></figcaption></figure>

## 配置Android工程

首先在Android Studio中打开新生成的安卓项目，你有可能会遇到一个gradle文件的异常错误。在launcher的build.gradle文件中找到如下部分并移除：

```gradle
signingConfigs {
    release {
        storeFile file('')
        storePassword ''
        keyAlias ''
        keyPassword ''
    }
}
```

有时你可能还会遇到signingConfig的配置问题。在launcher的build.gradle文件中找到如下部分，将signingConfig后的配置改为signingConfigs.debug：

```gradle
buildTypes {
    debug {
        ...
        signingConfig signingConfigs.debug
        ...
    }
    release {
        ...
        signingConfig signingConfigs.debug
        ...
    }
}
```

此时你的Android工程应该可以正常编译。

## 分析Android工程

目前你的Android工程结构应该如下图所示：

<figure><img src="../.gitbook/assets/image (10).png" alt="" width="503"><figcaption><p>Android项目结构</p></figcaption></figure>

可以看到该工程有两个模块：launcher和unityLibrary。简单介绍这两个模块如下：

#### launcher

launcher是整个应用的启动点，它的主要职责是与 Android 系统进行交互，处理应用的启动流程。这些启动流程与传统 Android 应用一致。

#### unityLibrary

unityLibrary 模块包含了所有与 Unity 引擎和游戏相关的代码和资源。这是游戏实际运行的核心模块。Unity 在打包过程中会将游戏内容和 Unity 引擎自身打包进这个模块。

#### 工作流程

* 当 `launcher` 模块调用 Unity 时，`unitylibrary` 模块中的 `UnityPlayerActivity` 类被激活。
* `UnityPlayerActivity` 类负责启动 Unity 引擎，加载必要的资源（如游戏场景、纹理等），并渲染画面。
* 游戏的逻辑、用户输入、物理引擎等所有功能都由 `unitylibrary` 中的 Unity 引擎管理。
* `unitylibrary` 模块会不断与 `launcher` 模块协作，以处理游戏的暂停、恢复和销毁等操作。

### 整体项目的配置

#### build.gradle文件（Project）

在Project层级的build.gradle文件中，加入如下字段：

```gradle
buildscript {
    repositories {
        google()
        mavenCentral()
    }

    dependencies {
        classpath 'com.google.gms:google-services:4.4.3'
    }
}
```

#### gradle.properties文件（Project）

在项目层级（而非全局层级）的gradle.properties文件中，增加以下选项：

```gradle
android.enableJetifier=true
android.useAndroidX=true
```

### launcher模块的配置

#### build.gradle文件

**增加google-services配置**

在此文件开头添加以下字段：

```gradle
apply plugin: 'com.google.gms.google-services'
```

#### google-services.json文件

将项目的google-services.json文件放置在launcher/src目录下。

#### AndroidManifest.xml文件

在此文件中的application字段中增加如下字段：

```xml

<uses-permission android:name="com.google.android.gms.permission.AD_ID"/>
<application android:label="@string/app_name" android:icon="@mipmap/app_icon" android:roundIcon="@mipmap/app_icon_round">
     <!-- This meta-data tag is required to use Google Play Services. -->
    <meta-data
        android:name="com.google.android.gms.ads.APPLICATION_ID"
        android:value="ca-app-pub-3940256099942544~3347511713"/>
</application>
```

{{< hint type="info" >}}
注意将SDK的包名和广告id替换成你所使用的对应包名和广告id。
{{< /hint >}}

进行以上配置后，你应该可以进行Android打包了。

## 广告源的引入

如果你需要引入某些特殊广告源，这些广告源可能会依赖于第三方Maven仓库。你应该在settings.gradle文件的dependencyResolutionManagement字段中配置这些仓库，例如你需要引入mintegral和pangle广告源，则settings.gradle中的dependencyResolutionManagement字段应该如下所示：

```gradle
dependencyResolutionManagement {
    repositoriesMode.set(RepositoriesMode.PREFER_SETTINGS)
    repositories {
        
        google()
        mavenCentral()
        maven {
            url  "https://dl-maven-android.mintegral.com/repository/mbridge_android_sdk_oversea"
        }
        maven {
            url 'https://android-sdk.is.com/'
        }
        maven {
            url 'https://artifact.bytedance.com/repository/pangle/'
        }
        flatDir {
            dirs "${project(':unityLibrary').projectDir}/libs"
        }
    }
}gr
```

具体广告源的引入请参考接入说明中的Ad SDK部分。

## 开启硬件加速

当你使用Admob Waterfall 作为广告组件时，其中使用了原生广告作为插屏和激励。根据谷歌的原生广告要求，你需要开启硬件加速。Unity项目导出为安卓工程后，默认没有开启此选项。

要开启硬件加速，你需要将导出的android工程中，unityLibrary下AndroidManifest.xml中的android:hardwareAccelerated设置true。
