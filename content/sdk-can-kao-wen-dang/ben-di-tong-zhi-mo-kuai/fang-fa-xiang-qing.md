---
title: "方法详情"
weight: 34
---
# 方法详情

{{< hint type="warning" >}}
在使用这些方法之前，你应该先阅读接入说明来进一步了解本地通知的使用。
{{< /hint >}}

## 公共方法详情

### sendAlarmRemind

发送一个SDK内置的默认样式通知。

{{< hint type="warning" >}}
&#x20;阅读接入说明来进一步了解如何使用本地通知。
{{< /hint >}}

**Cocos2dx:**

```cpp
void sendAlarmRemind(const std::vector<int>& hours, int beginAfterDays, int cancelAfterDays, 
                         int style, int requestCode, const std::string& actionName, 
                         const std::string& nameSpace)
```

**Unity:**

```csharp
public static void SendAlarmRemind(int[] hours, int beginAfterDays, int cancelAfterDays, 
                                          int style, int requestCode, string actionName, string nameSpace)
```

**返回值**

&#x20;无

**参数值**

| 参数名             | 参数描述                                 |
| --------------- | ------------------------------------ |
| hours           | 一个int数组，可以最多包含两个24小时制的时间值，表示要发送通知的时间 |
| beginAfterDays  | 一个int值，表示在这个天数后开始发送通知                |
| cancelAfterDays | 一个int值，表示在这个天数后停止发送通知                |
| style           | 一个int值，1表示使用默认的自定义样式，2表示使用默认大图样式     |
| requestCode     | 一个int值，用于唯一性表示某条通知                   |
| actionName      | 一个字符串，表示点击通知后所要唤起的action入口名称         |
| nameSpace       | 一个字符串，表示应用的命名空间，通常为此应用的包名            |

### sendCustomAlarmRemind

发送一个自定义样式通知。

{{< hint type="warning" >}}
阅读接入说明来进一步了解如何使用本地通知。
{{< /hint >}}

**Cocos2dx:**

```cpp
void sendCustomAlarmRemind(const std::vector<int>& hours, int beginAfterDays, int cancelAfterDays, 
                               int requestCode, int layoutResId, const std::vector<int>& notifyBgResIdsArray, 
                               const std::vector<int>& notifyTitleResIdsArray, 
                               const std::vector<int>& notifyDescResIdsArray, 
                               const std::string& actionName, const std::string& nameSpace);
```

**Unity:**

```csharp
public static void SendCustomAlarmRemind(int[] hours, int beginAfterDays, int cancelAfterDays, 
                                               int requestCode, int layoutResId, int[] notifyBgResIdsArray, 
                                               int[] notifyTitleResIdsArray, int[] notifyDescResIdsArray, 
                                               string actionName, string nameSpace)
```

**返回值**

无

**参数值**

| 参数名                    | 参数描述                                  |
| ---------------------- | ------------------------------------- |
| hours                  | 一个int数组，可以最多包含两个24小时制的时间值，表示要发送通知的时间  |
| beginAfterDays         | 一个int值，表示在这个天数后开始发送通知                 |
| cancelAfterDays        | 一个int值，表示在这个天数后停止发送通知                 |
| requestCode            | 一个int值，用于唯一性表示某条通知                    |
| layoutResId            | 一个int值，这个值为你要使用的layout文件的Android资源ID  |
| notifyBgResIdsArray    | 一个int数组，为你要使用的自定义layout背景的Android资源ID |
| notifyTitleResIdsArray | 一个int数组，为你要使用的自定义layout标题的Android资源ID |
| notifyDescResIdsArray  | 一个int数组，为你要使用的自定义layout描述的Android资源ID |
| actionName             | 一个字符串，表示点击通知后所要唤起的action入口名称          |
| nameSpace              | 一个字符串，表示应用的命名空间，通常为此应用的包名             |

### cancelAlarmRemind

取消指定requestCode的通知。

**Cocos2dx:**

```cpp
void cancelAlarmRemind(int requestCode);
```

**Unity:**

```csharp
public static void CancelAlarmRemind(int requestCode)
```

返回值

无

参数值

| 参数名         | 参数描述                        |
| ----------- | --------------------------- |
| requestCode | 一个int值，表示要取消的通知的requestCode |

