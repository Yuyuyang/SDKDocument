---
title: "接入说明"
weight: 35
---
# 接入说明

## 通知样式

本SDK提供三种SDK样式选择。

### 样式一：默认样式

&#x20;这是最简单的样式，可以提供最基本的通知功能。

<figure><img src="../../.gitbook/assets/image (3).png" alt=""><figcaption><p>折叠样式</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/image (4).png" alt=""><figcaption><p>展开样式</p></figcaption></figure>

如上图所示，默认样式包含背景图和通知文本。接下来详细说明你应该如何设置这些元素：

1. 小图标：此图标大小为40\*40，要求为背景透明，主体为一个不透明的图像，避免使用细节过多或复杂的图像。将此图标命名为 notify\_small\_icon.png，放置在你的游戏项目的res/drawable目录下。
2. 大图标：此图标大小为58\*58，可以是你的应用图标。将此图标命名为 notify\_big\_icon.png，放置在你的游戏项目的res/drawable目录下。
3. 自定义背景：大小为360\*64的自定义图片，请注意在不同设备上，此图片可能会被放置在不同颜色的背景上。将此背景图片命名为 notify\_bg.png，放置在你的游戏项目的res/drawable目录下。
4. 自定义通知文本：命名为 notify\_desc\_1 和 notify\_desc\_2，支持多语言适配。请注意文本不要太长以避免被截断。将自定义通知文本配置在你的strings.xml中。

在你的strings.xml应该配置如下部分来使用通知，请注意使用项目的真实配置：

```xml
<string name="notify_desc_1">Test Text. This is notify_desc_1!☕</string>
<string name="notify_desc_2">Test Text, This is notify_desc_2!☕</string>
<string name="notify_channel_id" translatable="false">test notify id</string>
<string name="notify_channel_name" translatable="false">test notify name</string>
```

{{< hint type="warning" >}}
&#x20;务必为你的游戏设置独特的 notify\_channel\_id 和 notify\_channel\_name，不要使用默认值！
{{< /hint >}}

### 样式二：大图样式

这种样式是Android提供的默认样式之一，其展开通知包含一张大图片。

<figure><img src="../../.gitbook/assets/image (5).png" alt=""><figcaption><p>折叠样式</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/image (6).png" alt=""><figcaption><p>展开样式</p></figcaption></figure>

如上图所示，和默认通知相比，大图通知包含了一张通知大图。具体说明大图通知的设置细节如下：

1. 小图标：要求和自定义通知一致。
2. 大图标：要求和自定义通知一致。
3. 通知大图：一张宽高比为2：1的图片，推荐分辨率为512\*_256或1024\*_&#x35;12。将此图片命名为 notify\_big\_pic.jpg，放置在你的游戏项目的res/drawable目录下。
4. 通知标题：命名为 notify\_title，作为展开后的通知标题。将通知标题配置在你的strings.xml中。
5. 自定义通知文本：命名为 notify\_desc\_1 和 notify\_desc\_2，支持多语言适配。请注意文本不要太长以避免被截断。将自定义通知文本配置在你的strings.xml中。

在strings.xml中，你需要额外配置 notify\_title，其余配置和自定义通知中保持一致。

```xml
<string name="notify_title" translatable="false">Test Title☕</string>
```

{{< hint type="warning" >}}
务必为你的游戏设置独特的 notify\_channel\_id 和 notify\_channel\_name，不要使用默认值！
{{< /hint >}}

### 样式三：自定义样式

这种样式类似于默认样式，但是提供了更丰富的通知样式配置项。

<figure><img src="../../.gitbook/assets/image (7).png" alt=""><figcaption></figcaption></figure>

如上图所示，自定义样式与默认样式类似，包含背景图和通知文本。不同的点在于这个layout样式由你自行提供，此layout的基本代码如下：

```xml
<?xml version="1.0" encoding="utf-8"?>
<RelativeLayout
    xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="fill_parent"
    android:layout_height="64dp">

    <ImageView
        android:id="@+id/notification_bg"
        android:layout_width="match_parent"
        android:layout_height="match_parent"
        android:scaleType="fitXY"
        android:src="@drawable/notify_bg" />

    <ImageView
        android:id="@+id/icon"
        android:layout_width="50dp"
        android:layout_height="50dp"
        android:layout_centerVertical="true"
        android:layout_marginLeft="10dp"
        android:scaleType="fitXY"
        android:src="@drawable/notify_big_icon" />

    <TextView
        android:id="@+id/notification_title"
        style="@style/TextAppearance.Compat.Notification.Title"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:layout_alignParentTop="true"
        android:layout_marginTop="10dp"
        android:layout_marginLeft="10dp"
        android:layout_toEndOf="@+id/icon"
        android:layout_toRightOf="@+id/icon"
        android:text="@string/notify_title"
        android:textSize="16sp"/>

    <TextView
        android:id="@+id/notification_desc"
        style="@style/TextAppearance.Compat.Notification.Info"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:layout_below="@id/notification_title"
        android:layout_marginTop="2dp"
        android:layout_marginLeft="10dp"
        android:layout_toEndOf="@+id/icon"
        android:layout_toRightOf="@+id/icon"
        android:text="@string/notify_desc_1"
        android:textSize="14sp"/>

</RelativeLayout>
```

{{< hint type="warning" >}}
你可以自行修改这个layout中的各项元素的样式，但所有元素的id值不应发生变化！
{{< /hint >}}

对于背景、标题和文本，本地通知模块会尝试使用id值找到此layout中的对应元素并进行设置。对于此layout中的其他值，你可以进行如下设置：

1. 小图标：此图标大小为40\*40，要求为背景透明，主体为一个不透明的图像，避免使用细节过多或复杂的图像。将此图标命名为 notify\_small\_icon.png，放置在你的游戏项目的res/drawable目录下。
2. 大图标：此图标大小为58\*58，可以是你的应用图标。将此图标命名为 notify\_big\_icon.png，放置在你的游戏项目的res/drawable目录下。

在你的strings.xml应该配置如下部分来使用通知，请注意使用项目的真实配置：

```xml
<string name="notify_channel_id" translatable="false">test notify id</string>
<string name="notify_channel_name" translatable="false">test notify name</string>
```

{{< hint type="warning" >}}
为你的游戏设置独特的 notify\_channel\_id 和 notify\_channel\_name，不要使用默认值！
{{< /hint >}}

## 应用配置

配置你的应用的AndroidManifest.xml以使用通知功能：

```xml
<!-- Notification permissions -->
<uses-permission android:name="android.permission.POST_NOTIFICATIONS" />

<application
  <!-- 其他配置 -->
  .....
  <!-- Alarm Receiver & Cancel Receiver -->
  <receiver android:name="com.shxysoft.gamesdk.core.notification.local.AlarmReceiver" android:exported="false" />
  <receiver android:name="com.shxysoft.gamesdk.core.notification.local.CancelAlarmReceiver" android:process=":remote" android:enabled="true" />

  <!-- 点击通知后要跳转的activit -->
 <activity
   <!-- 其他配置 -->
   ......
  <intent-filter>
    <category android:name="android.intent.category.LAUNCHER" />
    <action android:name="android.intent.action.MAIN" />
  </intent-filter>
  <intent-filter>
    <action android:name="Activity.ENTER" />
    <category android:name="android.intent.category.DEFAULT" />
  </intent-filter>
</activity>

</application>
```

{{< hint type="warning" >}}
保持AlarmReceiver和CancelAlarmReceiver与你使用的包名一致！
{{< /hint >}}

## 从游戏侧获取通知信息

你可以使用如下方法，在游戏启动时判断用户是否来自点击通知唤起：

```java
private void handleIntent(Intent intent) {
        if (intent != null && intent.getBooleanExtra("isFromNotification", false)) {
            //从通知启动，进行打点记录等操作
            //获取通知描述的index
            int descIndex = intent.getIntExtra("notifyDescIndex",-1);
            //获取通知背景的index，仅对自定义样式通知有效
            int bgIndex = intent.getIntExtra("notifyBgIndex",-1);
        }else{
            //不是从通知启动
        }
        
        
        
    }
```

## 最佳实践

初始化本地通知模块后，不要立即发送通知。由于权限请求是异步的，请务必在获得用户授权（或拒绝）结果后再发送通知。
