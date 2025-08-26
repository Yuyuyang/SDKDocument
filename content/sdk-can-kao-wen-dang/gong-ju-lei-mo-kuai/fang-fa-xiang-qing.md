---
title: "方法详情"
weight: 26
---
# 方法详情

### checkChromeBook

检查当前设备是否是Chromebook。

**Cocos2dx:**

```cpp
bool checkChromeBook()
```

**Unity:**

```csharp
public static bool CheckChromeBook()
```

#### 返回值

一个bool值，为true时表示当前设备为Chromebook；为false时表示当前设备不是Chromebook。

#### 参数值

无

### doRate

跳转到GooglePlay商店进行应用评分。

**Cocos2dx:**

```cpp
void doRate()
```

**Unity:**

```csharp
public static void DoRate()
```

#### 返回值

无

#### 参数值

无

### doShareText

通过系统的分享途径分享指定内容。

**Cocos2dx:**

```cpp
void doShareText(const string& textStr)
```

**Unity:**

```csharp
public static void DoShareText(string shareText)
```

#### 返回值

无

#### 参数值

| 参数名称    | 参数描述                    |
| ------- | ----------------------- |
| textStr | 一个string字符串，表示你要分享的文本内容 |

### copyToClipboard

复制指定内容到剪贴板。

**Cocos2dx:**

```cpp
void copyToClipboard(const string& content)
```

**Unity:**

```csharp
public static void CopyToClipboard(string text)
```

#### 返回值

无

#### 参数值

| 参数名称    | 参数描述                    |
| ------- | ----------------------- |
| content | 一个string字符串，表示你要复制的文本内容 |

### showToast

展示系统Toast

**Cocos2dx:**

```cpp
void showToast(const string& message)
```

**Unity:**

```csharp
public static void ShowToast(string message)
```

#### 返回值

无

#### 参数值

| 参数名称    | 参数描述                       |
| ------- | -------------------------- |
| message | 一个string字符串，表示你要展示的toast内容 |

### getTotalMemory

获取设备总内存大小（MB）

**Cocos2dx:**

```cpp
int getTotalMemory()
```

**Unity:**

```csharp
public static int GetTotalMemory()
```

#### 返回值

一个int值，表示设备的总内存大小（MB）

#### 参数值

无

### getAvailableMemory

获取设备当前可用内存大小（MB）

**Cocos2dx:**

```cpp
int getAvailableMemory()
```

**Unity:**

```csharp
public static int GetAvailableMemory()
```

#### 返回值

一个int值，表示设备的当前可用内存大小（MB）

#### 参数值

无

### generateRandomUUIDString

生成一个指定长度的UUID字符串

**Cocos2dx:**

```cpp
string generateRandomUUIDString(int length)
```

**Unity:**

```csharp
public static string GenerateRandomUUIDString(int length)
```

#### 返回值

一个string字符串，表示要生成的UUID字符串

#### 参数值

| 参数名称   | 参数描述               |
| ------ | ------------------ |
| length | 一个int值，表示要生成的字符串长度 |

### openWebUrl

打开一个url

**Cocos2dx:**

```cpp
void openWebUrl(const string& url)
```

**Unity:**

```csharp
public static void OpenWebURL(string url)
```

#### 返回值

无

#### 参数值

| 参数名称 | 参数描述                    |
| ---- | ----------------------- |
| url  | 一个string字符串，表示要打开的url地址 |

### sendEmail

发送使用指定主题和正文内容发送电子邮件到指定邮箱

**Cocos2dx:**

```cpp
void sendEmail(const string& recipient, const string& subject, const string& message)
```

**Unity:**

```csharp
public static void SendEmail(string recipient, string subject, string message)
```

#### 返回值

无

#### 参数值

| 参数名称      | 参数描述                   |
| --------- | ---------------------- |
| recipient | 一个string字符串，表示电子邮件收件地址 |
| subject   | 一个string字符串，表示电子邮件主题   |
| message   | 一个string字符串，表示电子邮件正文   |

### GetAndroidDensity

获取安卓层面的Density值，此方法只对Unity生效。

**Unity:**

```csharp
public static float GetAndroidDensity()
```

返回值

一个float值，表示当前安卓设备的Density值

参数值

无
