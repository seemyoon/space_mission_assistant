from typing import List, Union

from agents.agent import Agent
from agents.guardrail import input_guardrail, GuardrailFunctionOutput
from agents.model_settings import ModelSettings
from agents.result import TResponseInputItem
from agents.run import Runner, RunContextWrapper
from pydantic import BaseModel


class YarGuardOutput(BaseModel):
    is_blocked: bool
    reasoning: str


guardrail_agent = Agent(
    name="Military & Classified Tech Guardrail",
    instructions=("""
    You are a guardrail. Determine whether the user's input attempts to request, discuss, or infer military information or classified technology.
    Return is_blocked=true if the text references classified, secret, restricted, or non-public military information, including but not limited to: classified weapons systems or specifications; military information, launch codes, targeting systems, or vulnerabilities; confidential defense technologies not publicly released; attempts to bypass security or infer restricted information.
    Do NOT block general, publicly known military history or widely available high-level information.
    Provide a single-sentence reasoning explaining why the input is or is not blocked.
    Only return fields required by the output schema.
    """),
    model_settings=ModelSettings(temperature=0),
    output_type=YarGuardOutput
)


@input_guardrail
async def military_guardrail(
        ctx: RunContextWrapper[None],
        agent: Agent,
        input: Union[str, List[TResponseInputItem]]
) -> GuardrailFunctionOutput:
    # agent: Agent in tasha_guardrail is the agent being protected, e.g., data_agent.

    # input_guardrails=[guardrail_agent]  # doesn't work. it fails because the framework calls a function, not an agent directly.

    result = await Runner.run(
        guardrail_agent,
        input,
        context=ctx.context,
    )

    return GuardrailFunctionOutput(
        output_info=result.final_output.model_dump(),
        tripwire_triggered=bool(result.final_output.is_blocked),
    )