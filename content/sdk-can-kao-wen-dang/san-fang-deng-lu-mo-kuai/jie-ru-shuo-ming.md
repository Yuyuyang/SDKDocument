---
title: "接入说明"
weight: 29
---
# 接入说明

目前，三方登录模块支持以下三方登录方式。

## Google

仅支持Android平台。

要进行Google登录，你需要进行以下几个步骤。

### 配置Google登录后台

Google登录的后台配置在Google Cloud Console中进行配置。

打开你的游戏的Google Cloud Console，配置谷歌登录的OAuth项目。

{{< hint type="info" >}}
如果出现“Save failed. Requested entity already exists.”错误提示，说明该游戏的SHA-1证书指纹已在某个GCP项目中配置。通常情况下，如果你的游戏已接入Google Play游戏服务，那么这个提示中的SHA-1指纹很可能属于该游戏服务所使用的GCP项目。你需要在该GCP项目中配置Google第三方登录。
{{< /hint >}}

1. 完善OAuth统一屏幕信息

进入GCP的 API和服务 界面，选择 OAuth同意屏幕 选项，User Type 选择 外部。按照步骤向下推进。

<figure><img src="../../.gitbook/assets/00A8F109-F4E9-4cd7-BBB3-4D860BB47120_mosaic.png" alt=""><figcaption></figcaption></figure>

填写App information。App logo 和 App Domain部分不用填写，如果上传了Logo或填写了privacy policy和terms，会要求添加domain信息。

<figure><img src="../../.gitbook/assets/image.png" alt=""><figcaption></figcaption></figure>

点击Save and continue直到完成全部步骤。（后续页面保持默认设置即可）

<figure><img src="../../.gitbook/assets/image (1).png" alt=""><figcaption></figcaption></figure>

2. 创建Android 客户端ID

创建一个Android类型的客户端ID。在测试时使用你的debug SHA-1证书指纹；在发布前将此证书指纹更换为 GooglePlay 对应的SHA-1。

点击credentials-> create credentials->OAuth client ID

<figure><img src="../../.gitbook/assets/9BBF2818-A43E-44f7-A465-FF815B75D61D_mosaic (3).png" alt=""><figcaption></figcaption></figure>

Application type选择Android，并填写包名和SHA-1.

此处的SHA-1先用debug fingerprint，上线前再改为release的SHA-1（GooglePlay Console中获取）。

其他信息不用修改，也不需要verify app ownership，点击create即可。

<figure><img src="../../.gitbook/assets/8551AC0C-994B-4f3c-8DD1-D57AE07DA4C5_mosaic.png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/6D57B2A7-84FA-4938-A480-DC019C19EB02_mosaic.png" alt=""><figcaption></figcaption></figure>

3. 创建 Web 客户端ID

创建一个 Web 类型的客户端ID。将 JavaScript 来源 和 重定向 URI 字段留空。Application type选择web application。

<figure><img src="../../.gitbook/assets/86890EFE-33A1-4f21-9016-62634D2F1D83_mosaic.png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/AC47923A-D0E0-4015-AA73-019B602B3900_mosaic.png" alt=""><figcaption></figcaption></figure>

下载Json文件和复制客户端ID。

<figure><img src="../../.gitbook/assets/B8D41FEC-8148-440d-B0A9-A699B818F809_mosaic.png" alt=""><figcaption></figcaption></figure>

此时在你的凭据界面可看到两条 OAuth2.0 客户端ID，复制 **Web应用** 类型的客户端ID。

{{< hint type="danger" >}}
务必使用Web应用类型的客户端ID，使用Android类型的客户端ID可能导致登录失败。
{{< /hint >}}

以上步骤你可以参考：

{% embed url="https://developer.android.com/identity/sign-in/credential-manager-siwg" %}

### 初始化Google登录

使用游戏SDK的Login模块进行三方登录，在初始化时使用 **Web应用** 类型的客户端ID作为googleClientId参数的值。

## Apple

仅支持iOS平台。

## Facebook

支持Google/iOS双平台。

要进行Facebook登录，你需要进行以下几个步骤。

### 配置Facebook登录后台

1. 首先使用Facebook开发者平台创建一个游戏应用（如果尚未创建的话）。
2. 进入应用控制面板，在左侧产品目录下添加产品：使用 Facebook 登录 Gaming 平台。
3. 点击 快速启动，选择 Android 平台。
4. 前两步我们已经整合在了游戏SDK中，你需要关注第3步-第6步以完成后台配置。其中第4步你可以考虑同时配置debug密钥和Google Play使用的release密钥。你可以使用步骤中给出的方法，你也可以使用Ad SDK中的 getSignatureSHA1 获取当前包的签名。
5. 你可以启动单点登录，以避免用户每次登录都需要输入账户密码

### 初始化Facebook登录

1. 参考Facebook后台配置时的第6步，在strings文件中配置你的游戏的值
2. 参考Facebook后台配置时的第6步，在AndroidManifest.xml中配置对应的元素值
3. 在你的应用的activity中建立一个onActivityResult方法，在其中使用Login SDK的handleFacebookLoginResult方法以监听Facebook登录情况。

