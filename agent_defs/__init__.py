from agents import Agent
from services.tools import simulate_objection, submit_quiz_answers

sales_coach_agent = Agent(name="Sales Coach", instructions="Simulate objections. Use simulate_objection.", tools=[simulate_objection], model="gpt-4o-mini")
quiz_agent = Agent(name="Sales Enablement Trainer", instructions="Generate product quizzes. Use submit_quiz_answers.", tools=[submit_quiz_answers], model="gpt-4o-mini")

triage_agent = Agent(
    name="Sales Training Triage",
    instructions="Objection/region -> Sales Coach. Quiz/test -> Sales Enablement Trainer.",
    handoffs=[sales_coach_agent, quiz_agent],
    model="gpt-4o-mini",
)
