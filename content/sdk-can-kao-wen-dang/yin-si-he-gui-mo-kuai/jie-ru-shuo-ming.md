---
title: "接入说明"
weight: 24
---
# 接入说明

你可以使用 isGDPRCountry 方法来判断当前用户是否处于GDPR国家，对于处于GDPR国家的用户，你应该在首次启动时使用 startGDPR 方法来启动CMP流程，并且在设置页面或其他页面应该加入CMP按钮，点击此按钮后你应该调用 updateGDPR 方法来再次启动CMP流程。
