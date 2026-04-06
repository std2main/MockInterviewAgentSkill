---
description: 面试流程编排
---
1. 通过技能 @mock-interviewer 触发面试。
2. 建立 Session 目录，并启动 Persistent 终端调用后台 watcher 脚本收集进度快照。
3. 提供题目并进行交互（期间 watcher 将处理静默快照留存及空闲超时自动语音播报）。
4. 面试结束时生成 Artifacts 和性能报告，并关闭终止 watcher 后台进程。
