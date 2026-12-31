---
uid: "00064"
title: iOS本地、TestFlight和正式版构建号
type: CI
status: 待验收
importance:
emergency:
updated-time: '2026-12-31T10:19:50+08:00'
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

GitTogether 的 iOS 本地、TestFlight 和正式版构建共用 `yy.MMdd.序号`。以构建 Mac 的当地日期为准，每个 App 每天从 1 开始计数。同一归档导出、上传时沿用已有号码，其他平台继续单独计数。

## 需求原文

> 那我们所有的 iOS App 本地启动时，build no. 都统一用 yy.MMdd.序号，每天从 1 开始递增
>
> [Codex 对话](codex://threads/01a2c7c8-126c-79f3-be99-932d0be99120)

> 每款 App 各自每天从 1 开始，本地、TF 和正式版共用
>
> [Codex 对话](codex://threads/01a2c7e7-63e8-7e03-a6f6-8fb7b8c4f834)

# Comments

## 20261231-101950_Codex_GPT-6.3-ASTRA-HIGH-UNKNOWN

共享 Scheme `git-together` 已沿用原有计数器。iOS Release 无签名归档成功，读回构建号 `26.1231.2`，接续当日本地 Debug 的 `26.1231.1`。本次该项目只改构建配置，未上传或发布。

> [Codex 对话](codex://threads/01a2c7e7-63e8-7e03-a6f6-8fb7b8c4f834)

---

## 20261231-004410_Codex_GPT-6.3-ASTRA-HIGH-UNKNOWN

共享 Scheme `git-together` 在本地 iOS Debug 构建前取号，真机和模拟器共用计数。构建失败也占号，直接重开已安装的包不取号。隔离副本连续编译两次，实际产物的构建号从 26.1231.1 递增到 26.1231.2。

iPhone 17 Pro 模拟器（iOS 27.2）已原位安装并启动，读回构建号 `26.1231.1`。核对 iOS Release 配置仍为 `1`。隔离计数测试验证了同日递增和跨年后重置到 `27.0101.1`。真机未验证，未发布，待用户验收。

> [Codex 对话](codex://threads/01a2c7c8-126c-79f3-be99-932d0be99120)
