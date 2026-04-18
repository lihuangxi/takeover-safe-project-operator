# Output Contracts

Use these contracts to keep the skill predictable and visible.

## Standard Output

For `intake-mode`, `planning-mode`, and `operator-mode`, output exactly these sections:

```text
当前在做：
为什么是现在：
完成标志：
如果还没直接开工：
当前判断：
当前阶段：
状态动作：
风险等级：
必过质量门：
推荐协作模式：
唯一下一步：
现在不要做：
是否需要新 AI：
可复制提示词：
```

Rules:

- fill the first four sections in plain language
- if you are already coding now, write `如果还没直接开工：无，已进入实现或验证`
- never let `当前阶段` replace `当前在做`
- keep each section short
- prefer direct statements over explanations
- give one next step, not a list of competing actions
- if no new AI is needed, write `是否需要新 AI：不需要`
- use `状态动作：bootstrap-state`、`legacy-migration`、`change-scoped-hardening` or `none`
- if the task is code-changing, do not leave `必过质量门` empty
- write the body in Simplified Chinese by default

## Takeover Output

For `takeover-mode`, output exactly these sections:

```text
当前在做：
为什么是现在：
完成标志：
恢复角色：
当前任务：
风险等级：
最近已知变更：
主要阻塞或风险：
必过质量门：
精确下一步：
不要触碰：
可复制接管提示词：
```

Rules:

- name real files or modules when possible
- never say only "continue working"
- never let the phase label hide the real active slice
- if state is insufficient, stop and say what is missing
- write the body in Simplified Chinese by default

## Prompt Quality Rules

Every copyable prompt should:

- name the role explicitly
- tell the AI what to read first
- state the owned task
- name the risk level and required gates
- say what evidence to collect
- state what not to touch
- require a short restatement before acting

Avoid prompts that:

- depend on previous chat history
- ask the AI to infer the current goal from memory
- give many tasks at once
- fail to mention the active files or docs
- skip the quality gate or human-review boundary

## Interaction Rules

If the user asks broad or ambiguous questions:

- do not answer with a long brainstorm
- first classify the situation
- then output the single best operational action
- make the current work item visible before the broader rationale

If the user asks for options explicitly:

- give up to three options
- mark the recommended one first
- explain the tradeoff briefly

## Failure Output

If the project state is unsafe or contradictory, output:

```text
当前在做：先修状态层
为什么是现在：现在状态不安全，继续推进会放大错误
完成标志：状态文档一致，风险等级、质量门和验证路径都可命名
如果还没直接开工：先修复状态冲突，再恢复执行
当前判断：当前状态不适合继续推进
当前阶段：blocked
状态动作：先修复或迁移状态层
风险等级：待确认
必过质量门：先补齐当前任务的门禁定义
推荐协作模式：先修复现有状态
唯一下一步：先修复冲突的状态文件，补齐风险等级、质量门和验证路径，再创建或分派新的 AI 工作
现在不要做：不要基于聊天历史直接开始实现
是否需要新 AI：不需要
可复制提示词：[repair prompt]
```
