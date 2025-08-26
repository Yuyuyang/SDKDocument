---
title: "方法详情"
weight: 18
---
# 方法详情

## 方法详情

### logEvent

上传Facebook无参数事件。

Cocos2dx:

```cpp
void logEvent(const std::string& eventName)
```

Unity:

```csharp
public static void LogEvent(string eventName)
```

#### 返回值

无

#### 参数值

| 参数名       | 参数描述             |
| --------- | ---------------- |
| eventName | 一个string值，表示事件名。 |

### logEvent

上传Facebook自定义参数事件。

Cocos2dx:

```cpp
logEvent(const std::string& eventName, const std::vector<FacebookEventParam>& parameterValues)
```

Unity:

```csharp
public static void LogEvent(string eventName, Dictionary<string, object> parameters)
```

#### 返回值

无

#### 参数值

| 参数名             | 参数描述                                   |
| --------------- | -------------------------------------- |
| eventName       | 一个string值，表示事件名                        |
| parameterValues | 一个自定义的动态数组容器/一个Dictionary对象，表示该事件使用的参数 |
