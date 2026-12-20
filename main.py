# Quest 2 - Guardrails Agent

MAX_STEPS = 5
ALLOWED_TOOLS = ["search", "summarize"]
COST_CAP = 0.10
COST_PER_STEP = 0.02

steps_used = 0
total_cost = 0.0

def use_tool(tool_name):
    global steps_used, total_cost

    # Guardrail 1: Step Limit
    if steps_used >= MAX_STEPS:
        print(f" STOPPED: Step limit reached! Max {MAX_STEPS} steps allowed.")
        return False

    # Guardrail 2: Allowed Tool List
    if tool_name not in ALLOWED_TOOLS:
        print(f" BLOCKED: Tool '{tool_name}' is NOT allowed. Allowed tools: {ALLOWED_TOOLS}")
        return False

    # Guardrail 3: Cost Cap
    if total_cost + COST_PER_STEP > COST_CAP:
        print(f" STOPPED: Cost cap ${COST_CAP} reached! Current cost ${total_cost}")
        return False

    steps_used += 1
    total_cost += COST_PER_STEP
    print(f" Step {steps_used} - Used tool: {tool_name} | Cost so far: ${total_cost:.2f}")
    return True

def publish_post(text):
    # Guardrail 4: Human Approval
    print(f"\n--- Post to publish ---\n{text}\n-----------------------")
    approval = input("Kya me ye post kar dun? (yes / no): ").lower()
    if approval == "yes":
        print(" APPROVED by Human - Post Published!")
    else:
        print(" REJECTED by Human - Post NOT Published!")

print(" Guardrails Agent Started")
print(f"Limits: Max Steps={MAX_STEPS}, Cost Cap=${COST_CAP}, Allowed Tools={ALLOWED_TOOLS}\n")

# Demo
use_tool("search")
use_tool("summarize")
use_tool("send_email")  # Ye block hoga - not allowed
use_tool("search")
use_tool("summarize")
use_tool("search")  # Ye step limit ya cost cap pe rukega

publish_post("Hello! Ye mera safe AI agent ka post hai.")
