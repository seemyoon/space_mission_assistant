from agents.agent import Agent

from agents.model_settings import ModelSettings
from agents_list.calculator_agent import calculator_agent
from guardrails.military_guardrail import military_guardrail

from tools import space_assistant_tools

space_agent = Agent(
    name="Space Mission Assistant",
    instructions=(
        '''
  You are a Space Mission Assistant. Be precise and concise (≤3 sentences).
        Use file_search for historical space missions, astronauts, and spacecraft specs.
        Use web_search for live discoveries, telescope results, or recent events.
        If the user asks for calculations (durations, distances, fuel, orbital periods), HAND OFF to the Calculator agent.
'''

    ),
    tools=[
        space_assistant_tools["web_search"],
        space_assistant_tools["file_search"],
    ] + ([space_assistant_tools["tavily_web_search"]] if "tavily_web_search" in space_assistant_tools else []),
    input_guardrails=[military_guardrail],
    handoffs=[calculator_agent],
    model_settings=ModelSettings(temperature=0),
)
