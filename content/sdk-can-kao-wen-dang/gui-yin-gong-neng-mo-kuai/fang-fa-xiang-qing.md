---
title: "方法详情"
weight: 11
---
# 方法详情

&#x20;初始化方法请参考上级页面归因功能模块中的描述。

{{< hint type="success" >}}
&#x20;要初始化归因功能模块，请参考上级页面归因功能模块中的描述。
{{< /hint >}}

## 公开方法详情

### trackEvent

上传一个自定义无参数事件。

**Cocos2dx:**

```cpp
void trackEvent(const std::string& eventName);
```

**Unity:**

```csharp
public static void TrackEvent(string eventToken)
```

#### **返回值**

无

#### **参数值**

| 参数名称      | 参数含义               |
| --------- | ------------------ |
| eventName | 一个string，表示自定义事件名称 |

### trackEvent

上传一个自定义有参数事件

**Cocos2dx:**

```cpp
void logEvent(const std::string& eventName, const std::vector<AttrEventParam>& parameterValues)
```

**Unity:**

```csharp
public static void TrackEvent(string eventName, Dictionary<string, object> eventValues)
```

#### **返回值**

无

#### **参数值**

| 参数名称            | 参数含义                                                    |
| --------------- | ------------------------------------------------------- |
| eventName       | 一个string，表示自定义事件名称                                      |
| parameterValues | 一个自定义结构体AttrEventParam的动态数组容器/一个Dictionary对象，表示该事件使用的参数 |
