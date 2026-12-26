---
runs: 1
max_turns: 12
allowed_tools: [Read, Glob, Grep, Skill]
tags: [dev]
---
PreToolUse hook으로 모든 Bash 명령 전에 LLM 검사를 붙였더니 느려지고 오탐이 많아. 어떻게 할까?
