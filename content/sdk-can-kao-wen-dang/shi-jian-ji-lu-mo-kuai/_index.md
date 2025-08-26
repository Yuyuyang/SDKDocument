---
title: "事件记录模块"
weight: 19
description: 事件记录模块使用Firebase作为底层能力提供方，为GameSDK的其他模块和你的游戏项目提供事件记录的能力。
---
# 事件记录模块

事件记录模块作为GameSDK的基础模块之一，已经被包含在了GameSDK的Core库中。

本功能模块具体包括了以下三种能力：

1. 事件打点能力。你可以使用此功能模块提供的方法进行有参数和无参数的自定义事件打点。
2. 收益记录能力。本功能模块已经整合了Taichi收益分析方案，并且会在展示广告时进行自动记录。
3. Remote Config能力。本功能模块支持使用Firebase Remote Config获取int、string、double和bool类型的数值。

{{< hint type="success" >}}
本事件记录模块对应的方法接口类为 com.shxysoft.gamesdk.core.firebase.FirebaseSdk
{{< /hint >}}

## 初始化

{{< hint type="warning" >}}
事件记录模块的初始化会在基础功能模块的初始化中自动进行，你只需使用基础功能模块中的初始化方法。
{{< /hint >}}

## 公开方法

| 方法类型   | 方法描述                                                                               |
| ------ | ---------------------------------------------------------------------------------- |
| string | <p>getUserPseudoId<br>获取Firebase生成的伪UserId</p>                                     |
| void   | <p>setUserProperty<br>设置用户属性</p>                                                   |
| void   | <p>logEvent<br>上传一个自定义无参数事件</p>                                                    |
| void   | <p>logEvent<br>上传一个自定义有参数事件</p>                                                    |
| int    | <p>getIntRemoteConfig<br>获取一个int类型的Remote Config值</p>                              |
| string | <p>getStringRemoteConfig<br>获取一个string类型的Remote Config值</p>                        |
| double | <p>getDoubleRemote(const std::string&#x26; key)<br>获取一个double类型的Remote Config值</p> |
| bool   | <p>getBoolRemoteConfig<br>获取一个布尔类型的Remote Config值</p>                              |