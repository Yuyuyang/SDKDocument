---
title: "欢迎"
weight: 1
description: 欢迎使用本游戏SDK，本文档将为您介绍此SDK的各项功能，并对该SDK的API进行介绍。
bookCollapseSection: false
bookHidden: false
bookFlatSection: true
---
# 欢迎

欢迎使用本游戏SDK。本SDK为Android平台使用Cocos2dx引擎/Unity引擎的游戏项目提供了广告、Adjust、Firebase等多种基本能力。此外，本SDK亦提供了第三方登录、互联网存档、用户数据管理等多种能力。我们简单将这些能力介绍如下：

1. Ad SDK：为你的游戏项目提供广告能力，目前已支持Admob和AppLovin Max两种广告中介和横屏广告、插屏广告和激励广告三种广告格式。
2. Attr SDK：整合Adjust和AppsFlyer作为第三方归因平台，使用此SDK进行收益上传和用户追踪。
3. CMP SDK（GDPR SDK）：应欧盟及英国等国家/地区的隐私政策要求，在为用户展示广告前必须获得用户的显式同意。本SDK整合了Admob和AppLovin Max两种CMP（同意管理平台）以满足这一隐私要求。你可以根据所使用的广告聚合平台来选择对应的CMP。
4. Facebook SDK: 整合了Facebook所提供的自动收益追踪和其他自动打点功能。此外，我们还提供了Facebook提供的自定义事件上传的功能。
5. Firebase SDK：整合了Firebase所提供的广告收益记录和自定义打点的功能。在此SDK中，还整合了Taichi方案以提供广告收益分析的能力。本SDK会自动记录广告的收益并上报给Firebase。
6. Login SDK ：提供了第三方登录的能力。在安卓平台支持Google和Facebook，在iOS平台支持iOS和Facebook。在用户登录后，你可以获得用户在第三方平台对应的用户id，你可以使用该id来标记此用户。
7. Notification SDK：提供了自定义通知的能力。你可以自定义通知的样式和通知时间。
8. RemoteData SDK：提供了与远程服务器交互的能力。你可以使用此SDK进行远程存档。此SDK已经整合了排行榜功能，你可以使用此SDK实现游戏内的排行榜。
9. UserData SDK：底层使用protobuf，提供了比json更高效的轻量存储能力。你可以使用此SDK来存储游戏数据（因为和三方依赖的冲突，此SDK暂时移除）。