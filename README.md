# 🎙️ Mock Interviewer

A fully immersive, voice-enabled mock interview agent skill for Silicon Valley-style technical interviews.

## ✨ Features
- **🗣️ Voice Interaction**: Authentic interviewer voice with dynamic pacing and realistic conversational fillers.
- **📈 Adaptive Levels**: Scales from Entry-Level (L3) to Staff/Principal (L6+) covering Systems, Algorithms, SQL, and Frontend.
- **💼 JD Targeting**: Customizes technical questions to directly match your provided Job Description.
- **👀 Live Code Tracking**: A background watcher monitors your progress and intervenes if you stay silent for too long.
- **📝 Rigorous Process**: Forces you to define Time/Space complexity and pseudocode before writing real code.
- **📊 Detailed Reviews**: Automatically generates `code_review.md` (technical) and `english_review.md` (spoken English, pronunciation, and terminology).

## 🌟 Recommended Usage
This skill is designed strictly for the [Antigravity](https://github.com/google/antigravity) agentic AI assistant.

**Getting Started:**
1. **Fork** this repository to your GitHub account.
2. **Clone** your fork locally: `git clone <your-repo-url>`
3. **Open** the cloned folder in **Antigravity**, and ask the assistant to start a mock interview.

## 🛠️ Requirements
- `edge-playback` (in your PATH) for text-to-speech.
- Python 3+ for the tracker and report generation scripts.
