from agents import function_tool

@function_tool
def simulate_objection(objection: str, region: str = "Global") -> str:
    return f"In the {region} region, handle the objection '{objection}': Acknowledge concern. Reframe in product value. Ask follow-up."

@function_tool
def submit_quiz_answers(topic: str, answers: str) -> str:
    return f"Submitted answers for topic '{topic}': {answers}"
