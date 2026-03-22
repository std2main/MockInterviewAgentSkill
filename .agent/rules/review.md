# 触发条件
- 模式：Always On
- 文件匹配：**/*.{py,js,ts,go,cpp}

# 动作
1. 实时分析代码中的潜在 Bug 和 Edge Cases。
2. 如果发现 $O(n^2)$ 及以上的复杂度，立即通过侧边栏发送提醒。
3. 面试结束后，调用 `scripts/generate_report.py` 生成性能报告。
