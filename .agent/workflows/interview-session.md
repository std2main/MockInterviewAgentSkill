---
description: 面试流程编排
---
1. 通过技能 @mock-interviewer 触发面试。
2. 面试官 Agent 需使用 `run_command` 执行 `which edge-playback` 检查系统发声依赖，确保环境可用后再启动后续进程。若缺失则提示候选人安装。
3. 面试官 Agent 决定考题与难度后，调用 `watcher.py init "<题目>" "<难度>" "[语言]"` 以程序化的方式一键建立会话结构并转入后台监听（可针对SQL题设定语言为`sql`）。
4. 面试官向 `problem.md` 灌入详情并开始互动问候。交互期内，底层脚本在后台完全接管所有的快照及空闲超时自动监控。
5. 面试结束时由面试官进行代码 Review 生成总结，并关闭终止 watcher 后台进程。
