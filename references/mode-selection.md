# Mode Selection

Use this file to choose the right operating mode quickly.

## intake-mode

Choose this mode when:

- the request is new
- the user has not yet defined clear scope
- no stable state docs exist
- the conversation is drifting into broad ideation

Main goal:

- prevent scope drift
- classify the request
- create the minimum safe operating structure
- make the first concrete artifact visible immediately

Default output:

- request size: `tiny`, `standard`, or `large`
- initial risk level
- current concrete artifact or decision
- recommended collaboration mode
- at most three high-yield questions
- first AI role to create
- one copyable startup prompt

## planning-mode

Choose this mode when:

- enough artifacts exist to define goals and non-goals
- the user wants a first execution slice
- the project has moved beyond raw intake but is not yet in steady execution

Main goal:

- define the current objective
- define non-goals
- define the minimum demonstrable slice
- choose the smallest useful role set
- keep the concrete slice more visible than the broad phase

Default output:

- current objective
- non-goals
- current phase
- current slice
- risk level
- required quality gates
- next execution slice
- what not to do yet

## operator-mode

Choose this mode when:

- the project is active
- the user asks "what should I do now"
- the user asks which AI to create next
- the user is stuck between multiple reasonable actions

Main goal:

- produce one next action, not many options
- keep the project aligned with the current state docs
- make it obvious whether implementation starts now or why it does not

Default output:

- current phase
- current highest priority task
- current concrete work item
- main blocker
- risk level
- required quality gates
- whether a new AI is needed
- one copyable prompt if needed

## takeover-mode

Choose this mode when:

- the current AI lost context
- the user wants to open a fresh conversation
- another AI must resume safely from project docs

Main goal:

- recover from docs alone
- refuse unsafe continuation if state is missing
- make the resumed slice explicit instead of hiding behind the phase label

Default output:

- resumed role
- active task
- current concrete work item
- main blocker
- risk level
- verification or evidence gap
- exact next step
- one copyable takeover prompt

## Tie-break Rules

If more than one mode seems plausible:

1. choose `takeover-mode` if context loss is involved
2. otherwise choose `operator-mode` if the project is already active
3. otherwise choose `planning-mode` if the scope is mostly known
4. otherwise choose `intake-mode`

## Wrong-Mode Warnings

Treat the chosen mode as wrong if:

- it produces many open questions instead of one next action during active execution
- it pushes implementation before acceptance is defined
- it recommends new roles without a real task boundary
- it assumes chat history is the source of truth
- it repeats a broad phase label while the real active slice stays implicit
- it spends multiple turns re-reading docs without moving a task, artifact, verification record, or decision
