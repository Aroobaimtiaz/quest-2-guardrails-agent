# Demo of 4 Guardrails

1. Step Limit Demo:
Run agent 6 times - 6th time it stops and says "Step limit reached"

2. Allowed Tool Demo:
Try use_tool("send_email") - It blocks and says "NOT allowed"

3. Cost Cap Demo:
Each step costs $0.02, after $0.10 it stops and says "Cost cap reached"

4. Human Approval Demo:
Before publishing, it asks "Kya me ye post kar dun? (yes/no)"
If you type yes -> Published
If you type no -> NOT Published
