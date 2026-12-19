# Architecture

## Components
1. Android client: Compose UI, local encrypted storage, voice UX, Android integrations.
2. Backend: authentication, conversation orchestration, memory service, model adapter.
3. Model adapter: provider-neutral interface; M0 can be added without coupling app code to a vendor.
4. Action broker: produces typed proposals. Android performs actions only after the user approves.

## Trust boundaries
- Never execute arbitrary shell commands or arbitrary accessibility gestures from model output.
- Use allowlisted Android intents and narrow integrations.
- Confirm before sending messages, deleting data, payments, or sharing private information.
- Keep credentials out of source control; use environment variables / secret storage.
- Per-user memory must be isolated by authenticated user ID and encrypted at rest.
