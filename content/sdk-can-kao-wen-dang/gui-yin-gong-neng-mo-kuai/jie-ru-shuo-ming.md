---
title: "接入说明"
weight: 12
---
# 接入说明

在使用归因SDK时，你可以使用Adjust或者AppsFlyer两种归因模块。这两种模块都需要在自定义的Application中调用initialize方法进行初始化。

## 接入测试

### Adjust

在接入归因模块后，你需要将initialize方法中的isDebug标志位设置为true以开启沙盒模式，此时在Adjust后台切换到沙盒模式可以看到新增的安装和事件。

### AppsFlyer

在接入归因模块后，你需要将initialize方法中的isDebug标志位设置为true，此时本地AppsFlyer会打印Debug日志。要测试AppsFlyer是否已经接入成功，你需要进入AppsFlyer面板的SDK对接测试页面进行测试。

{{< hint type="warning" >}}
测试完成后，请务必设置isDebug标志位为false。
{{< /hint >}}

### Singular

在接入归因模块后，请与市场部门人员联系使用SDK对接测试页面进行测试。Singular的本地日志打印由你的基础功能模块中设置的日志打印标志位决定。



