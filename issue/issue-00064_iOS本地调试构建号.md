---
uid: "00064"
title: iOS本地调试构建号
type: CI
status: 待验收
importance:
emergency:
updated-time: '2026-12-31T00:44:10+08:00'
created-time: '2026-12-31T00:39:45+08:00'
start-time: '2026-12-31T00:39:45+08:00'
closed-time:
created-version:
closed-version:
estimated-workhour:
actual-workhour:
commit-related: []
updated-by: github.com/DDonlien
created-by: github.com/DDonlien
assignees: [github.com/DDonlien]
tags: [iOS]
---

# Description

GitTogether 的本地 iOS Debug 构建使用 `yy.MMdd.序号`。以构建 Mac 的当地日期为准，每个 App 每天从 1 开始计数。保留原来的发布版本和其他平台构建号。

## 需求原文

> 那我们所有的 iOS App 本地启动时，build no. 都统一用 yy.MMdd.序号，每天从 1 开始递增
>
> [Codex 对话](codex://threads/01a2c7c8-126c-79f3-be99-932d0be99120)

# Comments

## 20261231-004410_Codex_GPT-6.3-ASTRA-HIGH-UNKNOWN

共享 Scheme `git-together` 在本地 iOS Debug 构建前取号，真机和模拟器共用计数。构建失败也占号，直接重开已安装的包不取号。隔离副本连续编译两次，实际产物的构建号从 26.1231.1 递增到 26.1231.2。

iPhone 17 Pro 模拟器（iOS 27.2）已原位安装并启动，读回构建号 `26.1231.1`。核对 iOS Release 配置仍为 `1`。隔离计数测试验证了同日递增和跨年后重置到 `27.0101.1`。真机未验证，未发布，待用户验收。

> [Codex 对话](codex://threads/01a2c7c8-126c-79f3-be99-932d0be99120)
