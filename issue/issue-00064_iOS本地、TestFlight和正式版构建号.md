---
uid: "00064"
title: iOS本地、TestFlight和正式版构建号
type: CI
status: 待验收
importance:
emergency:
updated-time: '2027-01-03T01:30:21+08:00'
created-time: '2026-12-31T00:39:45+08:00'
start-time: '2026-12-31T00:39:45+08:00'
closed-time:
created-version:
closed-version:
estimated-workhour:
actual-workhour:
commit-related:
  - 2452156455bdaaa30823465478bd2f753023549d
  - 3ca738e10deed66ee43dcece9275590d2e14a83d
  - c1d6a2a33c7a6289a75d311366db5b455e48eb84
updated-by: github.com/DDonlien
created-by: github.com/DDonlien
assignees: [github.com/DDonlien]
tags: [iOS]
---

# Description

GitTogether 的 iOS 本地、TestFlight 和正式版构建共用 `yy.MMdd.序号`。以构建 Mac 的当地日期为准，每个 App 每天从 1 开始计数。同一归档导出、上传时沿用已有号码，其他平台继续单独计数。

App 内显示每日构建号时，月日段固定四位。例如 `27.103.1` 显示为 `27.0103.1`，原始构建号和旧版单段编号保持不变。

## 需求原文

> 那我们所有的 iOS App 本地启动时，build no. 都统一用 yy.MMdd.序号，每天从 1 开始递增
>
> [Codex 对话](codex://threads/01a2c7c8-126c-79f3-be99-932d0be99120)

> 每款 App 各自每天从 1 开始，本地、TF 和正式版共用
>
> [Codex 对话](codex://threads/01a2c7e7-63e8-7e03-a6f6-8fb7b8c4f834)

> 把这条规范同步到我们所有 iOS App 的 AGENTS.md
>
> [Codex 对话](codex://threads/01a2c7c8-126c-79f3-be99-932d0be99120)

> TestFlight 里，那我们所有 App 内的构建号显示都统一强制补齐四位吧
>
> AGENTS.MD文档也同步这个规范
>
> [Codex 对话](codex://threads/01a2c7c8-126c-79f3-be99-932d0be99120)

# Comments

## 20270103-013021_Codex_GPT-6.3-ASTRA-MEDIUM-UNKNOWN

**来自 Codex Agent，模型：GPT-6.3-Astra-Medium**

> 2452156455bdaaa30823465478bd2f753023549d（上次构建号规范提交）

GitTogether 设置页已补齐构建号的月日段。Swift 验证覆盖漏零、已有四位、两位数序号、旧编号及异常输入，9 个用例通过，iOS 模拟器编译通过。已核对六个项目的 `AGENTS.md` 与 App 标准模板的每日构建号规则一致。

> [Codex 对话](codex://threads/01a2c7c8-126c-79f3-be99-932d0be99120)

---

## 20270103-011632_Codex_GPT-6.3-ASTRA-HIGH-UNKNOWN

**来自 Codex Agent，模型：GPT-6.3-Astra-High**

> 既有构建号实现提交 `c1d6a2a33c7a6289a75d311366db5b455e48eb84`、`3ca738e10deed66ee43dcece9275590d2e14a83d`

根目录 `AGENTS.md` 已纳入 [App 模板的每日构建号规则](https://github.com/DDonlien/agent-template/blob/6992c5c4279fe2a320291b272e3fba0d0ba3bba6/app-agent-template/AGENTS.md#ios-每日构建号)。同步更新了 `ios/AGENTS.md` 到根规则的链接。逐字对比和 Git 差异检查通过。本次只同步规范，未修改构建脚本或发布 App。

> [Codex 对话](codex://threads/01a2c7c8-126c-79f3-be99-932d0be99120)

---

## 20261231-101950_Codex_GPT-6.3-ASTRA-HIGH-UNKNOWN

共享 Scheme `git-together` 已沿用原有计数器。iOS Release 无签名归档成功，读回构建号 `26.1231.2`，接续当日本地 Debug 的 `26.1231.1`。本次该项目只改构建配置，未上传或发布。

> [Codex 对话](codex://threads/01a2c7e7-63e8-7e03-a6f6-8fb7b8c4f834)

---

## 20261231-004410_Codex_GPT-6.3-ASTRA-HIGH-UNKNOWN

共享 Scheme `git-together` 在本地 iOS Debug 构建前取号，真机和模拟器共用计数。构建失败也占号，直接重开已安装的包不取号。隔离副本连续编译两次，实际产物的构建号从 26.1231.1 递增到 26.1231.2。

iPhone 17 Pro 模拟器（iOS 27.2）已原位安装并启动，读回构建号 `26.1231.1`。核对 iOS Release 配置仍为 `1`。隔离计数测试验证了同日递增和跨年后重置到 `27.0101.1`。真机未验证，未发布，待用户验收。

> [Codex 对话](codex://threads/01a2c7c8-126c-79f3-be99-932d0be99120)
