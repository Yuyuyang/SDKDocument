---
title: "内购功能模块"
weight: 14
description: 内购功能模块提供应用内商品购买的能力。
---
# 内购功能模块

内购功能模块使用如下GameSDK功能库：

<table><thead><tr><th width="135">功能库</th><th width="288">Gradle依赖项</th><th width="104">最新版本</th><th>说明</th></tr></thead><tbody><tr><td>Billing</td><td>com.shxysoft.gamesdk:gamesdk-billing</td><td>1.1.0</td><td>提供GooglePlay内购支持</td></tr></tbody></table>

{{< hint type="success" >}}
本内购功能模块对应的方法接口类为 com.shxysoft.gamesdk.core.billing.BillingSdk
{{< /hint >}}

## GooglePlay内购介绍

在本SDK中，我们集成了Google Play 结算库以提供应用内购买服务。我们建议您在使用本SDK前阅读Google Play 结算库的官方集成文档，这有助于您顺利的接入内购代码：

{% embed url="https://developer.android.google.cn/google/play/billing/integrate?hl=zh-cn" %}
Google Play 结算库官方集成文档
{% endembed %}

### 内购介绍

在谷歌提供的结算系统中，游戏内的商品可以被分为以下三类：

* 消耗类商品(Consume) 游戏内的钻石等可以重复购买的商品
* 非消耗类商品(Non-Consume) 去广告特权等仅可以购买一次的商品
* 订阅类商品(Subs) 月卡等有有效期限制的商品

消耗类商品和非消耗类商品又统称为 INAPP类商品，订阅类商品的标识为SUBS类商品。这些商品有如下特征：

* INAPP类商品：购买是单次行为，默认情况下均为非消耗类商品，购买后无法再次购买。如果需要再次购买，需要在购买成功后调用consume方法以将此商品标记为已消耗。可以查询未消耗的此类商品。
* SUBS类商品：购买后会根据周期自动扣费。可以查询用户已激活的此类商品。

### 订阅（SUBS）配置建议

* 我们建议对于订阅类商品，同一个productId下仅配置一个baseplanId。这意味着对于不同期限的订阅（一周、一个月、三个月等），您的项目应该配置不同的productId。
* 为了避免重复扣费，当用户有订阅处于生效状态时，您应该不允许用户继续购买订阅。
* 如果您的项目有订阅选项，请确保用户可以在应用内跳转到GooglePlay的订阅管理界面以符合GooglePlay的管理规范。您可以在使用如下代码进行跳转。

Cocos2dx:

```cpp
UtilSdk::getInstance()->openURL("https://play.google.com/store/account/subscriptions")
```

Unity:

```csharp
UtilSdk.OpenWebURL("https://play.google.com/store/account/subscriptions")
```

## 初始化

本SDK的Android版本初始化在Java的Activity类的onCreat()方法中执行。

### init(Activity activity, String productIds)

初始化Billing SDK。需要将productId传递进入Billing SDK中。

```java
public static void init(Activity activity, String productIds)
```

#### 返回值

无

#### 参数值

| 参数名        | 参数描述                                                                                                                                                                                                                                |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| activity   | 安卓的Activity                                                                                                                                                                                                                         |
| productIds | <p>一个String类型，表示你的产品id。具体格式为：</p><ol><li>次序为消耗型商品、非消耗型商品、订阅</li><li>相同类型的商品之间使用 &#x26; 连接，不同类型的商品之间用 | 分隔。</li><li>可参考如下字符串："consumeid1&#x26;consumeid2|nonconsumeid1&#x26;nonconsumeid2|subscribeid1&#x26;subscribeid2"。</li></ol> |

## 公用方法

| 方法类型        | 方法描述                                                        |
| ----------- | ----------------------------------------------------------- |
| bool        | <p>isReady<br>判断SDK是否已经与GooglePlay建立连接，准备就绪</p>             |
| void        | <p>setProductIds<br>设置你的商品id</p>                            |
| void        | <p>queryInappProductDetails<br>查询InApp类型产品的详细信息</p>         |
| void        | <p>querySubsProductDetails<br>查询应用内订阅的详细信息</p>              |
| void        | <p>restoreInappPurchase<br>恢复InApp类型的购买</p>                 |
| void        | <p>restoreSubsPurchase<br>恢复Subs类型的购买</p>                   |
| void        | <p>purchase<br>购买某个产品</p>                                   |
| void        | <p>consume<br>消耗某个产品</p>                                    |
| long        | <p>getSubscribeExpiresTimeInMillis<br>获取某个订阅的到期时间（以毫秒计）</p> |
| std::string | <p>getDescription<br>获取某个产品的详情描述</p>                        |
| std::string | <p>getLocalPrice<br>获取某个产品的本地价格字符串</p>                      |
| std::string | <p>getCurrencyCode<br>获取用户的本地货币代码</p>                       |