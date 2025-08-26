---
title: "方法详情"
weight: 37
---
# 方法详情

## 公开方法详情

### getAssetStatus

用于获取指定名称的资产的状态。对于fast-follow和on-demand类型的资产来说，在启动下载前你应该使用此方法检查对应资产是否已经下载到本地。在使用此方法前，你应该使用 registerListener 方法以注册状态检查回调。状态信息会通过你使用 registerListener 方法注册的回调返回。

Cocos2dx/Axmol：

```cpp
void getAssetStatus(const std::string& assetName, const StringParamCallback& failedCallback)
```

Unity:

```csharp
public static void GetAssetStatus(string assetName, GameSdkStringParamVoidCallback callback)
```

返回值

无

参数值

| 参数名                     | 参数详情                                                                       |
| ----------------------- | -------------------------------------------------------------------------- |
| assetName               | 一个字符串，表示要获取状态的资产名称                                                         |
| failedCallback/callback | StringParamCallback/GameSdkStringParamVoidCallback 类型的回调函数，表示某个名称的资产状态获取失败 |

### fetchAssets

开始获取指定名称的资产。你只需要对fast-follow和on-demand类型的资产使用此方法。在使用此方法前，你应该使用 registerListener 方法以注册状态检查回调。下载的进度信息会通过你使用 registerListener 方法注册的回调返回。

Cocos2dx/Axmol:

```cpp
void fetchAssets(const std::string& assetName)
```

Unity:

```csharp
public static void FetchAssets(string assetName)
```

返回值

无

参数值

| 参数名       | 参数详情             |
| --------- | ---------------- |
| assetName | 一个字符串，表示要下载的资产名称 |

### getAssetPath

获取资产的本地路径。

Cocos2dx/Axmol:

```cpp
void getAssetPath(const std::string& assetName, int assetType, const StringStringParamCallback& successCallback, const StringParamCallback& failedCallback)
```

Unity:

```csharp
public static void GetAssetPath(string assetName, int assetType, GameSdkStringStringParamVoidCallback successCallback, GameSdkStringParamVoidCallback failedCallback)
```

返回值

无

参数值

| 参数名             | 参数详情                                                                                   |
| --------------- | -------------------------------------------------------------------------------------- |
| assetName       | 一个字符串，表示要获取路径的资产名称                                                                     |
| assetType       | 一个int值，表示要获取的资产类型：1表示install-time类型资产，2表示fast-follow类型资产，3表示on-demand类型资产              |
| successCallback | StringStringParamCallback / GameSdkStringStringParamVoidCallback类型的回调函数，返回获取的资产名称和资产路径 |
| failedCallback  | StringParamCallback / GameSdkStringParamVoidCallback类型的回调函数，返回失败的资产名称                  |

### cancelAssetDownload

取消指定资产的下载，该方法是“尽力而为”的

Cocos2dx/Axmol：

```cpp
void cancelAssetDownload(const std::string& assetName)
```

Unity:

```csharp
public static void CancelAssetDownload(string assetName)
```

返回值

无

参数值

| 参数名       | 参数详情               |
| --------- | ------------------ |
| assetName | 一个字符串，表示要取消下载的资产名称 |

### removeAsset

从本地移除指定已下载的资产

Cocos2dx/Axmol:

```cpp
void removeAsset(const std::string& assetName)
```

Unity:

```csharp
public static void RemoveAsset(string assetName)
```

返回值

无

参数值

| 参数名       | 参数详情             |
| --------- | ---------------- |
| assetName | 一个字符串，表示要移除的资产名称 |

### registerListener

注册PAD监听回调，该回调用于处理fast-follow和on-demand类型的资产状态更新。此方法注册一个回调函数，该回调函数接收如下参数：

1. assetName，一个字符串，表示所监听的资产名称
2. assetStatus，一个int值，表示所监听的资产的状态，具体含义请查看[Play Asset Delivery官方说明](https://developer.android.com/reference/com/google/android/play/core/assetpacks/model/AssetPackStatus)
3. errorCode，一个int值，表示所监听资产返回的错误码，具体含义请查看 [Play Asset Delivery官方错误码说明](https://developer.android.com/reference/com/google/android/play/core/assetpacks/model/AssetPackErrorCode.html)。
4. totalBytes，一个long值，表示下载资产的总大小，单位为字节
5. bytesDownloaded，一个long值，表示已下载资产的大小，单位为字节
6. transferProgressPercentage，一个int值，表示下载资产的传输进度百分比，取值范围为0到100

Cocos2dx/Axmol:

```cpp
void registerListener(const PADAssetStatusUpdatedCallback& callback)
```

Unity:

```csharp
public static void RegisterListener(GameSdkPADAssetStatusUpdatedCallback callback)
```

返回值

无

参数值

| 参数名      | 参数详情                                                                         |
| -------- | ---------------------------------------------------------------------------- |
| callback | PADAssetStatusUpdatedCallback / GameSdkPADAssetStatusUpdatedCallback类型的回调函数。 |

### unregisterListener

取消注册PAD监听回调

Cocos2dx/Axmol

```cpp
void unregisterListener()
```

Unity:

```csharp
public static void UnregisterListener()
```

返回值

无

参数值

无
