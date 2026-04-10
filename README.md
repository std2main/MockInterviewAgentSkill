# 🎙️ Mock Interviewer (Agent Skill)

Turn your everyday workspace into a realistic, high-pressure Silicon Valley technical interview! The **Mock Interviewer** agent skill provides a fully immersive, voice-enabled mock interview experience tailored to your desired job level and technical stack. 

Whether you're preparing for Entry-Level, Mid-Level, Senior, or Staff/Principal roles, this agent rigorously evaluates both your technical problem-solving capabilities and your professional English communication skills.

## ✨ Key Features

- **🗣️ Authentic Voice Interaction**: Simulates a real interviewer using `edge-playback` with dynamic pacing, conversational fillers ("um", "let's see"), and patience adjustments when you ask for clarification.
- **📈 Adaptive Leveling & Roles**: 
  - Supports multiple levels: Junior (L3/P5), Mid-Level (L4/P6), Senior (L5/P7), and Staff/Principal (L6+/P8+).
  - Test varying domains: Distributed Systems, Algorithms, Database/SQL, or Frontend Architecture.
- **💼 Job Description (JD) Targeting**: Feed it a specific JD to get customized scenarios and system design questions strictly relevant to your target role.
- **👀 Real-time Code Observation**: Spawns a background `watcher.py` daemon to monitor your coding folder in real-time, intervening if you get stuck for too long without communicating.
- **🚫 Anti-Repetition Tracking**: Automatically scans your `interviews/` history to guarantee you never get the exact same question twice.
- **📝 Rigorous Process Enforcement**: Enforces real-world interview behaviors. You are explicitly forced to dictate Time/Space complexity and diagram pseudocode in your scratchpad before you are allowed to write any formal code.
- **📊 Dual-Track Evaluation Reports**: Concludes every session with two detailed, persisted artifacts:
  - `code_review.md`: Deep-dive into technical architecture, code quality, and uncovered edge cases.
  - `english_review.md`: Dedicated analysis of your spoken English grammar, pronunciation clarity, and the accuracy of your technical terminology.

## 🚀 How it Works

1. **Initialization**: The agent automatically runs environment checks for `edge-playback` and initializes a pristine, timestamped session under `interviews/`.
2. **Setup**: It provisions an isolated interview session directory containing your initial `problem.md`, `log.md`, and an empty `solution.py/sql`. If doing SQL, it will auto-generate DB schemas and sample data.
3. **The Interview**: You verbally communicate your thought process and clarify ambiguities. The agent is strictly instructed *not* to make assumptions—if you are unclear, it will interrupt and ask for clarification, just like a real engineer.
4. **Code Tracking**: The background watcher creates standard snapshots of your code and maintains a `.heartbeat` signal during active discussion to measure your velocity.
5. **Conclusion**: The agent concludes the session using `generate_report.py`, providing a final score, generating your dual reviews, and cataloging the session folder by difficulty and performance.

## 🌟 Recommended Usage

**This skill is highly recommended to be used within the [Antigravity](https://github.com/google/antigravity) agentic AI coding assistant.** Antigravity's deep integration with terminal command execution, file system tracking, and background processes provides the precise foundation this mock interviewer needs to dynamically observe your workspace and conduct a lifelike interview.

## 🛠️ Requirements
- `edge-playback` executable accessible in your PATH for TTS capabilities.
- Python 3+ for background watcher and report generation scripts.

***

*Created to elevate technical readiness and communication precision for top-tier software engineering roles.*
