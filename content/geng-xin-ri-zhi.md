---
title: "更新日志"
weight: 39
---
# 更新日志

## 更新-2025年8月26日

### GameSDK BoM 3.6.5版本

| 制品名称                                                     | 更新前版本号 | 更新后版本号 |
| -------------------------------------------------------- | ------ | ------ |
| com.shxysoft.gamesdk:gamesdk-ads-admobwaterfalladapter   | 1.1.2  | 1.1.3  |
| com.shxysoft.gamesdk:gamesdk-attribution-adjustadapter   | 1.1.2  | 1.1.3  |
| com.shxysoft.gamesdk:gamesdk-attribution-singularadapter | 1.0.5  | 1.0.6  |
| com.shxysoft.gamesdk:gamesdk-cmp-admobadapter            | 2.0.0  | 2.0.1  |
| com.shxysoft.gamesdk:gamesdk-cmp-maxadapter              | 1.1.0  | 1.1.1  |

### Admob Waterfall Ads 1.1.3版本

<mark style="background-color:blue;">Changed:</mark>

1. native广告在点击跳转2s后会自动关闭
2. 优化：native广告和native banner广告的加载现在在后台线程中执行

### Adjust 1.1.3版本

<mark style="background-color:blue;">Changed:</mark>

在获取归因信息后，现在SDK会将用户的network信息存为名称为user\_channel的Firebase用户属性

### Singular 1.0.6版本

<mark style="background-color:blue;">Changed:</mark>

在获取归因信息后，现在SDK会将用户的network信息存为名称为user\_channel的Firebase用户属性

### Admob CMP 2.0.1版本

<mark style="background-color:blue;">Changed:</mark>

在获取用户的同意信息后，现在SDK会将会将用户的广告等级信息存为名称为CMPConsentLevel的Firebase用户属性。具体含义请参考 隐私合规模块中getAdLevels的方法详情

### Max CMP 1.1.1版本

<mark style="background-color:blue;">Changed:</mark>

在获取用户的同意信息后，现在SDK会将会将用户的广告等级信息存为名称为CMPConsentLevel的Firebase用户属性。具体含义请参考 隐私合规模块中getAdLevels的方法详情

## 更新-2025年8月19日

### GameSDK BoM 3.6.4版本

| 制品名称                                                      | 更新前版本号 | 更新后版本号 |
| --------------------------------------------------------- | ------ | ------ |
| com.shxysoft.gamesdk:gamesdk-ads-admobwaterfalladapter    | 1.1.0  | 1.1.2  |
| com.shxysoft.gamesdk:gamesdk-unityadapter                 | 2.2.1  | 2.2.2  |
| com.shxysoft.gamesdk:gamesdk-core                         | 2.5.4  | 2.5.5  |
| com.shxysoft.gamesdk:gamesdk-attribution-adjustadapter    | 1.1.1  | 1.1.2  |
| com.shxysoft.gamesdk:gamesdk-attribution-appsflyeradapter | 1.2.0  | 1.2.1  |
| com.shxysoft.gamesdk:gamesdk-attribution-singularadapter  | 1.0.4  | 1.0.5  |

### Admob Waterfall Ads 1.1.2版本

<mark style="background-color:blue;">Changed:</mark>

优化日志处理逻辑

优化打点逻辑

### Unity Adapter 2.2.2版本

<mark style="color:$primary;background-color:blue;">Changed:</mark>

优化日志处理逻辑

### Core 2.5.5版本

优化日志处理逻辑

### Adjust 1.1.2版本

<mark style="background-color:blue;">Changed:</mark>

上传自定义事件后，自动使用Firebase进行打点

### AppsFlyer 1.2.1版本

<mark style="background-color:blue;">Changed:</mark>

上传自定义事件后，自动使用Firebase进行打点

### Singular 1.0.5版本

<mark style="background-color:blue;">Changed:</mark>

上传自定义事件后，自动使用Firebase进行打点

## 更新-2025年7月24日

### GameSDK BoM 3.6.1版本&#x20;

| 制品名称                              | 更新前版本号 | 更新后版本号 |
| --------------------------------- | ------ | ------ |
| com.shxysoft.gamesdk:gamesdk-core | 2.5.3  | 2.5.4  |

### Core 2.5.4版本

<mark style="background-color:green;">Feature:</mark>

增加设置用户属性的方法

## 更新-2025年7月21日

### GameSDK BoM 3.6.0版本

{{< hint type="success" >}}
此版本有如下环境改动：

1. AGP版本升级至8.6.0，Gradle版本升级至8.7
2. targetSDK版本升级至35
{{< /hint >}}

| 制品名称                                                   | 更新前版本号 | 更新后版本号 |
| ------------------------------------------------------ | ------ | ------ |
| com.shxysoft.gamesdk:gamesdk-ads-admobadapter          | 2.1.1  | 2.2.0  |
| com.shxysoft.gamesdk:gamesdk-ads-admobwaterfalladapter | 1.0.44 | 1.1.0  |
| com.shxysoft.gamesdk:gamesdk-billing                   | 1.0.5  | 1.1.0  |

### Admob 2.2.0版本

<mark style="background-color:blue;">Changed:</mark>

Admob依赖升级至 24.4.0 版本

### Admob Waterfall Ads 1.1.0版本

<mark style="background-color:blue;">Changed:</mark>

1. Admob依赖升级至 24.4.0 版本
2. 优化游戏暂停时的广告处理逻辑
3. 加入首日用户的广告行为归因打点

### Billing 1.1.0版本

<mark style="background-color:blue;">Changed:</mark>

Billing依赖升级至7.1.1版本

## 更新-2025年7月10日

### GameSDK BoM 3.5.15版本

| 制品名称                                                   | 更新前版本号 | 更新后版本号 |
| ------------------------------------------------------ | ------ | ------ |
| com.shxysoft.gamesdk:gamesdk-ads-admobwaterfalladapter | 1.0.37 | 1.0.44 |

### Admob Waterfall Ads 1.0.44版本：

<mark style="background-color:blue;">Changed:</mark>

1. 优化插屏广告/原生广告的加载逻辑
2. 优化广告轮次加载失败时的处理逻辑
3. 优化native banner广告替换banner广告的处理逻辑

## 更新-2025年7月4日

### GameSDK BoM 3.5.8版本

| 制品名称                                 | 更新前版本号 | 更新后版本号 |
| ------------------------------------ | ------ | ------ |
| com.shxysoft.gamesdk:gamesdk-billing | 1.0.4  | 1.0.5  |

### Billing 1.0.5版本

<mark style="background-color:blue;">Changed:</mark>

当恢复购买流程中无法获得有效Purchase对象时，执行恢复购买成功回调

当购买流程中无法获得有效Purchase对象时，执行购买成功回调

## 更新-2025年6月26日

### GameSDK BoM 3.5.7版本

SDK打包环境升级至AGP 8.1.1

| 制品名称                                                   | 更新前版本号 | 更新后版本号 |
| ------------------------------------------------------ | ------ | ------ |
| com.shxysoft.gamesdk:gamesdk-pad                       | 新增     | 1.0.2  |
| com.shxysoft.gamesdk:gamesdk-core                      | 2.4.1  | 2.5.3  |
| com.shxysoft.gamesdk:gamesdk-data-remote               | 1.0.1  | 1.0.2  |
| com.shxysoft.gamesdk:gamesdk-ads-admobwaterfalladapter | 1.0.35 | 1.0.37 |
| com.shxysoft.gamesdk:gamesdk-cocos2dxadapter           | 2.1.0  | 2.2.0  |
| com.shxysoft.gamesdk:gamesdk-unityadapter              | 2.1.0  | 2.2.1  |
| com.shxysoft.gamesdk:gamesdk-axmoladapter              | 1.0.1  | 1.1.0  |

### PAD 1.0.2版本

<mark style="background-color:green;">Feature:</mark>

新增PAD SDK，添加对Play Asset Delivery功能的支持，该功能允许应用使用谷歌的PAD服务分发应用资源

### Core 2.5.3版本

<mark style="background-color:green;">Feature:</mark>

增加对PAD功能模块的适配

<mark style="background-color:blue;">Changed:</mark>

修改混淆规则以适配AGP版本的升级变动

### Remote Data 1.0.2版本

<mark style="background-color:blue;">Changed:</mark>

对字段为空时增加容错

### Admob Waterfall Ads 1.0.37版本：

<mark style="background-color:blue;">Changed:</mark>

&#x20;新增移除Banner Ad时的打点，尝试修复移除Banner后再展示时的崩溃问题

### Cocos2dx Adapter 2.2.0版本

&#x20;<mark style="background-color:green;">Feature:</mark>

新增对PAD SDK的支持

### Unity Adapter 2.2.1

<mark style="background-color:green;">Feature:</mark>

新增对PAD SDK的支持

<mark style="background-color:blue;">Changed:</mark>

统一广告回调时的方法名称大小写

### Axmol Adapter 1.1.0

<mark style="background-color:green;">Feature:</mark>

新增对PAD SDK的支持

## 更新-2025年6月13日

### GameSDK BoM 3.4.1版本

| 制品名称                                      | 更新前版本号 | 更新后版本号 |
| ----------------------------------------- | ------ | ------ |
| com.shxysoft.gamesdk:gamesdk-axmoladapter | 新增     | 1.0.1  |
| com.shxysoft.gamesdk:gamesdk-core         | 2.3.4  | 2.4.1  |

### Axmol Adapter 1.0.1版本

<mark style="background-color:green;">Feature：</mark>

新增Axmol Adapter，添加对Axmol游戏引擎的支持，该引擎是Cocos2dx的一个改版引擎

### Core 2.4.1版本

<mark style="background-color:green;">Feature:</mark>

增加对Axmol引擎的适配

## 更新-2025年6月11日

### GameSDK BoM 3.3.10版本

| 制品名称                                                   | 更新前版本号 | 更新后版本号 |
| ------------------------------------------------------ | ------ | ------ |
| com.shxysoft.gamesdk:gamesdk-ads-admobwaterfalladapter | 1.0.33 | 1.0.35 |

### Admob Waterfall Ads 1.0.35版本

<mark style="background-color:blue;">Changed:</mark>

自定义瀑布流广告模块新增生命周期检测，避免应用在后台时进行无效请求

## 更新-2025年5月30日

### GameSDK BoM 3.3.7版本

| 制品名称                                                   | 更新前版本号 | 更新后版本号 |
| ------------------------------------------------------ | ------ | ------ |
| com.shxysoft.gamesdk:gamesdk-ads-admobwaterfalladapter | 1.0.30 | 1.0.33 |

### Admob Waterfall Ads 1.0.33版本

<mark style="background-color:red;">Fixed：</mark>

1. 修复普遍banner的二次初始化问题
2. 修复普通banner的AdView二次设置可见性的问题
3. 修复native banner失败次数过多导致的long数据溢出，从而错误重设尝试间隔的问题

## 更新-2025年5月27日

### GameSDK BoM 3.3.4版本

| 制品名称                                                   | 更新前版本号 | 更新后版本号 |
| ------------------------------------------------------ | ------ | ------ |
| com.shxysoft.gamesdk:gamesdk-ads-admobwaterfalladapter | 1.0.29 | 1.0.30 |
| com.shxysoft.gamesdk:gamesdk-core                      | 2.3.2  | 2.3.4  |

### Admob Waterfall Ads 1.0.30版本

<mark style="background-color:red;">Fixed:</mark>

更改native banner的默认高度值，使其与调整后的native banner高度一致

### Core 2.3.4版本

<mark style="background-color:blue;">Changed:</mark>

1. 通知模块加入对资源id的校验，防止错误资源id引起的崩溃
2. 改变通知中Intent的Flag模式，防止Unity游戏出现点击通知后重新加载正在运行的游戏进程

## 更新-2025年5月15日

### GameSDK BoM 3.3.1版本

| 制品名称                                                   | 更新前版本号 | 更新后版本号 |
| ------------------------------------------------------ | ------ | ------ |
| com.shxysoft.gamesdk:gamesdk-ads-admobwaterfalladapter | 1.0.28 | 1.0.29 |

### Admob Waterfall Ads 1.0.29版本

<mark style="background-color:blue;">Changed:</mark>

新增对瀑布流id按照优先级进行排序的逻辑，防止id的顺序配置错误引起广告不按照正确顺序加载

## 更新-2025年5月14日

### GameSDK BoM 3.3.0版本

| 制品名称                                                      | 更新前版本号 | 更新后版本号 |
| --------------------------------------------------------- | ------ | ------ |
| com.shxysoft.gamesdk:gamesdk-attribution-appsflyeradapter | 1.1.1  | 1.2.0  |

### AppsFlyer 1.2.0版本

<mark style="background-color:blue;">Changed:</mark>

1. AppsFlyer使用的版本依赖升级至6.17.0
2. 使用ROI 360中的方法上报广告收益

## 更新-2025年5月12日

### GameSDK BoM 3.2.26版本

| 制品名称                                                   | 更新前版本号 | 更新后版本号 |
| ------------------------------------------------------ | ------ | ------ |
| com.shxysoft.gamesdk:gamesdk-ads-admobwaterfalladapter | 1.0.26 | 1.0.28 |

### Admob Waterfall Ads 1.0.28版本

<mark style="background-color:blue;">Changed:</mark>

修改native banner的样式

## 更新-2025年5月7日

### GameSDK BoM 3.2.24版本

| 制品名称                                                   | 更新前版本号 | 更新后版本号 |
| ------------------------------------------------------ | ------ | ------ |
| com.shxysoft.gamesdk:gamesdk-ads-admobwaterfalladapter | 1.0.19 | 1.0.26 |
| com.shxysoft.gamesdk:gamesdk-ads-admobadapter          | 2.1.0  | 2.1.1  |

### Admob Waterfall Ads 1.0.26版本

<mark style="background-color:red;">Fixed:</mark>

1. 修复 Banner 展示成功后，未调用Banner广告的展示回调的问题
2. 修复获取Banner高度异常的问题，现在banner高度在返回时不再计算缩放比例
3. 修复native banner获取高度时为空的问题，现在native banner有一个默认的预设高度

### Admob Ads 2.1.1版本

<mark style="background-color:red;">Fixed:</mark>

1. 修复获取Banner高度异常的问题，现在banner高度在返回时不再计算缩放比例

## 更新-2025年4月27日

### GameSDK BoM 3.2.16版本

| 制品名称                                                   | 更新前版本号 | 更新后版本号 |
| ------------------------------------------------------ | ------ | ------ |
| com.shxysoft.gamesdk:gamesdk-ads-admobwaterfalladapter | 1.0.12 | 1.0.19 |
| com.shxysoft.gamesdk:gamesdk-billing                   | 1.0.3  | 1.0.4  |

### Admob Waterfall Ads 1.0.19版本

<mark style="background-color:blue;">Changed:</mark>

1. 修改Banner广告展示代码， 确保广告加载在广告展示后执行
2. 修改隐藏Banner广告代码，确保广告状态在当前广告显示之后重置
3. 修改native banner加载失败后的逻辑，现在当native banner加载失败时不再对已缓存的native banner进行清空
4. 修改showBanner的逻辑，现在即使不展示任何banner也会启动一个15s的广告计时器
5. 修改native banner的模板代码和样式，加入显式的setIconView以修复meta广告源native banner判定为不显示的问题

### Billing 1.0.4版本

<mark style="background-color:red;">Fixed:</mark> 加入对Google Billing库中的混淆规则，修复Singular无法解析purchase对象的问题

## 更新-2025年4月18日

### GameSDK BoM 3.2.8版本

| 制品名称                                                     | 更新前版本号 | 更新后版本号 |
| -------------------------------------------------------- | ------ | ------ |
| com.shxysoft.gamesdk:gamesdk-ads-admobwaterfalladapter   | 1.0.10 | 1.0.12 |
| com.shxysoft.gamesdk:gamesdk-attribution-singularadapter | 1.0.3  | 1.0.4  |

### Admob Waterfall Ads 1.0.12版本

<mark style="background-color:red;">Fixed:</mark> 修复 当showbanner（true）和loadbanner重复调用时，native banner多次重复请求的问题

<mark style="background-color:blue;">Changed:</mark>&#x20;

1. 当native bannr加载成功时，如果当前正在显示native banner，不再立刻替换当前native banner
2. 增加激励广告加载成功后的回退逻辑
3. 增加showbanner方法的展示屏蔽，当banner当前展示状态与showbanner方法中一致时，屏蔽此次外部调用

### Singular 1.0.4版本

<mark style="background-color:red;">Fixed:</mark> 修复使用欧洲国家语言时，DMA判断调用在初始化之前导致的crash问题

## 更新-2025年4月15日

### GameSDK BoM 3.2.6版本

| 制品名称                                                      | 更新前版本号 | 更新后版本号 |
| --------------------------------------------------------- | ------ | ------ |
| com.shxysoft.gamesdk:gamesdk-core                         | 2.2.2  | 2.3.2  |
| com.shxysoft.gamesdk:gamesdk-ads-admobwaterfalladapter    | 1.0.8  | 1.0.10 |
| com.shxysoft.gamesdk:gamesdk-billing                      | 1.0.2  | 1.0.3  |
| com.shxysoft.gamesdk:gamesdk-attribution-adjustadapter    | 1.1.0  | 1.1.1  |
| com.shxysoft.gamesdk:gamesdk-attribution-appsflyeradapter | 1.1.0  | 1.1.1  |
| com.shxysoft.gamesdk:gamesdk-attribution-singularadapter  | 新增     | 1.0.3  |

### Core 2.3.2版本

<mark style="background-color:red;">Changed:</mark>

提供 Singular 支持

<mark style="background-color:blue;">Fixed:</mark>

修复通知点击跳转错误的问题

### Admob Waterfall Ads 1.0.10版本

<mark style="background-color:blue;">Fixed:</mark>

修复banner广告切换定时器未能正确停止的问题

<mark style="background-color:red;">Changed:</mark>

修改native banner的展示逻辑，不再于展示前销毁原有的native banner的View，而是仅进行隐藏/展示操作

新增逻辑：native banner展示成功立刻替换当前显示的广告

native banner打点时，记录真实格式为native，展示格式为banner

### Billing 1.0.3版本

<mark style="background-color:orange;">Changed:</mark>

使用带有purchase参数的AttrSDK方法追踪内购收入

### Adjust 1.1.1版本

<mark style="background-color:red;">Changed:</mark>

更新方法实现以兼容Core 2.3.0版本

### AppsFlyer 1.1.1版本

<mark style="background-color:red;">Changed:</mark>

更新方法实现以兼容Core 2.3.0版本

### Singular 1.0.3版本

<mark style="background-color:green;">Feature:</mark>

&#x20;新增Sigular SDK支持，Singular是与Adjust和AppsFlyer类似的第三方MMP平台

## 更新-2025年4月10日

### GameSDK BoM 3.1.10版本

| 制品名称                              | 更新前版本号 | 更新后版本号 |
| --------------------------------- | ------ | ------ |
| com.shxysoft.gamesdk:gamesdk-core | 2.2.1  | 2.2.2  |

### Core 2.2.2版本

<mark style="background-color:blue;">Fixed:</mark>

1. 修复BillingManagerFactory中使用错误BillingManager类名导致Billing适配器加载失败的问题

## 更新-2025年4月7日

### GameSDK BoM 3.1.9版本

| 制品名称                                                   | 更新前版本号 | 更新后版本号 |
| ------------------------------------------------------ | ------ | ------ |
| com.shxysoft.gamesdk:gamesdk-ads-admobwaterfalladapter | 1.0.7  | 1.0.8  |
| com.shxysoft.gamesdk:gamesdk-billing                   | 1.0.1  | 1.0.2  |

### Admob Waterfall Ads 1.0.8版本

<mark style="background-color:blue;">Fixed:</mark>

1. 修复 native banner 进行收益打点时，广告格式异常的问题

### Billing 1.0.2版本

<mark style="background-color:red;">Changed:</mark>

1. 修改内购收益归因时的订单号过滤规则，新规则要求更加严格

## 更新-2025年3月31日

### GameSDK BoM 3.1.8版本

| 制品名称                                                   | 更新前版本号 | 更新后版本号 |
| ------------------------------------------------------ | ------ | ------ |
| com.shxysoft.gamesdk:gamesdk-ads-admobwaterfalladapter | 1.0.0  | 1.0.7  |
| com.shxysoft.gamesdk:gamesdk-core                      | 2.2.0  | 2.2.1  |

### Admob Waterfall Ads 1.0.7版本

<mark style="background-color:red;">Changed:</mark>&#x20;

1. 修改native banner的样式
2. 去广告模式开启时，不再加载和展示banner广告

<mark style="background-color:blue;">Fixed:</mark>

1. 修复普通banner加载完成后直接展示的问题
2. 修复remove方法执行时未正确设置展示标志位的问题
3. 广告库内部进行判空处理以避免潜在崩溃
4. 移动对某些UI组件操作的位置到UI线程中，以避免崩溃问题

### Core 2.2.1版本

<mark style="background-color:blue;">Fixed:</mark>

1. 修复AttrManagerFactory中使用错误AppsFlyer类名导致AppsFlyer适配器加载失败的问题

## 更新-2025年3月25日

### GameSDK BoM 3.1.0版本

| 制品名称                                                   | 更新前版本号 | 更新后版本号 |
| ------------------------------------------------------ | ------ | ------ |
| com.shxysoft.gamesdk:gamesdk-ads-admobwaterfalladapter | 新增     | 1.0.0  |
| com.shxysoft.gamesdk:gamesdk-cocos2dxadapter           | 2.0.0  | 2.1.0  |
| com.shxysoft.gamesdk:gamesdk-unityadapter              | 2.0.5  | 2.1.0  |
| com.shxysoft.gamesdk:gamesdk-ads-maxadapter            | 1.1.0  | 1.2.0  |
| com.shxysoft.gamesdk:gamesdk-ads-admobadapter          | 2.0.0  | 2.1.0  |
| com.shxysoft.gamesdk:gamesdk-core                      | 2.1.0  | 2.2.0  |

### Admob Waterfall Ads 1.0.0版本

<mark style="background-color:green;">Feature：</mark>新增Admob Ads 1.0.0，基于Admob的自定义瀑布流广告实现

### Cocos2dx 适配器 2.1.0版本

<mark style="background-color:red;">Changed:</mark> 新增激励广告、插屏广告、横屏广告的点击和展示回调

### Unity 适配器 2.1.0版本

<mark style="background-color:red;">Changed:</mark> 新增激励广告、插屏广告、横屏广告的点击和展示回调

### Max Ads 1.2.0版本

<mark style="background-color:red;">Changed:</mark>&#x20;

1. 新增激励广告、插屏广告、横屏广告的点击和展示回调
2. 为某些内部方法增加废弃标记，这些方法将在下个主要版本更新后不再可用

### Admob Ads 2.1.0版本

<mark style="background-color:red;">Changed:</mark>&#x20;

1. 新增激励广告、插屏广告、横屏广告的点击和展示回调
2. 为某些内部方法增加废弃标记，这些方法将在下个主要版本更新后不再可用

### Core 2.2.0版本

<mark style="background-color:red;">Changed:</mark>&#x20;

1. 为某些内部方法增加废弃标记，这些方法将在下个主要版本更新后不再可用
2. BaseSDK.init 增加一个debug标志位，提供一种新的初始化方式
3. Firebase 增加一个瀑布流广告使用的广告收益打点方法
4. Firebase 增加Performance Monitor功能，以配合瀑布流广告使用
5. Ad SDK更改初始化方法，将原有方法标记为废弃，此方法将在下个主要版本更新后不再可用

## 3.0.0(2025/3/18)

<mark style="background-color:red;">Changed:</mark>

1. <mark style="background-color:red;">Breaking Change.</mark> Cocos2dx Adapter的回调中，改写为runOnGLThread来实现线程切换。
2. Billing 增加三个回调，以避免可能的返回不执行回调的情况。

## 2.0.5(2025/2/25)

<mark style="background-color:blue;">Fixed:</mark>

1. 修复notificationSDK中requestCode和layoutResID的顺序颠倒问题

## 2.0.4(2025/2/25)

<mark style="background-color:red;">Changed:</mark>

1. &#x20;unityAdapter关闭minify以正确找到unityPlayerActivity

## 2.0.2(2025/2/20)

<mark style="background-color:blue;">Fixed:</mark>

1. unityAdapter模块中加入混淆代码

## 2.0.0(2025/2/20)

<mark style="background-color:blue;">Fixed:</mark>

1. 修复unityAdapter模块中AndroidManifest.xml中的错误

<mark style="background-color:red;">Changed:</mark>

1. <mark style="background-color:red;">Breaking Change.</mark> Admob依赖更新到23.6.0

<mark style="background-color:green;">Feature:</mark>

1. <mark style="background-color:green;">通知模块增加取消指定通知的方法</mark>

## 1.0.3(2025/2/19)

<mark style="background-color:blue;">Fixed:</mark>

1. 更新缺失的unityAdapter模块

<mark style="background-color:red;">Changed:</mark>

1. notification.local 加入自定义requestCode参数以满足发送多个不同通知的需要
2. 更新miniSdk要求为21

## 1.0.1(2025/2/18)

<mark style="background-color:red;">Changed:</mark>

1. RemoteData 加入连接超时和读写超时处理
2. Adjust 在初始化完成时获取归因信息并进行打点
3. max ads 移除已经过时的生效时间判断逻辑

<mark style="background-color:green;">Feature:</mark>

1. 更新通知样式实现方法

## 1.0.0 (2025/1/13)

正式推出1.0.0版本。

## 1.0.0-rc1（2024/12/13）

整合unity和cocos2dx两个版本SDK，统一为使用线上maven仓库形式引入。

此版本接口与原Cocos2dx 5.1.0版本/原Unity 2.0.1版本一致。
