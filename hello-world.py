from __future__ import annotations
from agents import Agent, Runner

import os
# agent = Agent(name="Assistant", instructions="You are a helpful assistant", model="gpt-4.1-mini")
#
# result = Runner.run_sync(agent, "Write a haiku about recursion in programming.")
# print(result.final_output)

# # Handoffs
# import asyncio
#
# spanish_agent = Agent(
#     name="Spanish agent",
#     instructions="You only speak Spanish.",
# )
#
# english_agent = Agent(
#     name="English agent",
#     instructions="You only speak English",
# )
#
# triage_agent = Agent(
#     name="Triage agent",
#     instructions="Handoff to the appropriate agent based on the language of the request.",
#     handoffs=[spanish_agent, english_agent],
# )
#
#
# async def main():
#     result = await Runner.run(triage_agent, input="Hola, ¿cómo estás?")
#     print(result.final_output)
#     # ¡Hola! Estoy bien, gracias por preguntar. ¿Y tú, cómo estás?
#
#
# if __name__ == "__main__":
#     asyncio.run(main())

# # Functions
# from agents import function_tool, RawResponsesStreamEvent, RunItemStreamEvent
# import asyncio
# from openai.types.responses import ResponseTextDeltaEvent
#
#
# @function_tool
# def get_weather(city: str) -> str:
#     print(city)
#     return f"rainy"
#     return f"The weather in {city} is sunny."
#
#
# agent = Agent(
#     name="Hello world",
#     instructions="You are a helpful agent.",
#     tools=[get_weather],
# )
#
#
# async def main():
#     async for event in  Runner.run_streamed(agent, input="What's the weather in Tokyo?").stream_events():
#         if isinstance(event, RawResponsesStreamEvent):
#             if isinstance(event.data, ResponseTextDeltaEvent):
#                 print(event.data.delta, end="", flush=True)
#         # print(type(event))
#     # print(result.final_output)
#     # The weather in Tokyo is sunny.
#
#
# if __name__ == "__main__":
#     asyncio.run(main())
#
# # Structured model outputs
# from openai import OpenAI
# from pydantic import BaseModel
#
# client = OpenAI()
#
# class CalendarEvent(BaseModel):
#     name: str
#     date: str
#     participants: list[str]
#
# response = client.responses.parse(
#     model="gpt-4o-2024-08-06",
#     input=[
#         {"role": "system", "content": "Extract the event information."},
#         {
#             "role": "user",
#             "content": "Alice and Bob are going to a science fair on Friday.",
#         },
#     ],
#     text_format=CalendarEvent,
# )
#
# event = response.output_parsed
#
#
# client = OpenAI()
#
# class Step(BaseModel):
#     explanation: str
#     output: str
#
# class MathReasoning(BaseModel):
#     steps: list[Step]
#     final_answer: str
#
# response = client.responses.parse(
#     model="gpt-4o-2024-08-06",
#     input=[
#         {
#             "role": "system",
#             "content": "You are a helpful math tutor. Guide the user through the solution step by step.",
#         },
#         {"role": "user", "content": "how can I solve 8x + 7 = -23"},
#     ],
#     text_format=MathReasoning,
# )
#
# math_reasoning = response.output_parsed
#
#
# # {
# #   "steps": [
# #     {
# #       "explanation": "Start with the equation 8x + 7 = -23.",
# #       "output": "8x + 7 = -23"
# #     },
# #     {
# #       "explanation": "Subtract 7 from both sides to isolate the term with the variable.",
# #       "output": "8x = -23 - 7"
# #     },
# #     {
# #       "explanation": "Simplify the right side of the equation.",
# #       "output": "8x = -30"
# #     },
# #     {
# #       "explanation": "Divide both sides by 8 to solve for x.",
# #       "output": "x = -30 / 8"
# #     },
# #     {
# #       "explanation": "Simplify the fraction.",
# #       "output": "x = -15 / 4"
# #     }
# #   ],
# #   "final_answer": "x = -15 / 4"
# # }
#
#
# # routing
# import asyncio
# import uuid
#
# from openai.types.responses import ResponseContentPartDoneEvent, ResponseTextDeltaEvent
#
# from agents import Agent, RawResponsesStreamEvent, Runner, TResponseInputItem, trace
#
# """
# This example shows the handoffs/routing pattern. The triage agent receives the first message, and
# then hands off to the appropriate agent based on the language of the request. Responses are
# streamed to the user.
# """
#
# french_agent = Agent(
#     name="french_agent",
#     instructions="You only speak French",
# )
#
# spanish_agent = Agent(
#     name="spanish_agent",
#     instructions="You only speak Spanish",
# )
#
# english_agent = Agent(
#     name="english_agent",
#     instructions="You only speak English",
# )
#
# triage_agent = Agent(
#     name="triage_agent",
#     instructions="Handoff to the appropriate agent based on the language of the request.",
#     handoffs=[french_agent, spanish_agent, english_agent],
# )
#
#
# async def main():
#     # We'll create an ID for this conversation, so we can link each trace
#     conversation_id = str(uuid.uuid4().hex[:16])
#
#     msg = input("Hi! We speak French, Spanish and English. How can I help? ")
#     agent = triage_agent
#     inputs: list[TResponseInputItem] = [{"content": msg, "role": "user"}]
#
#     while True:
#         # Each conversation turn is a single trace. Normally, each input from the user would be an
#         # API request to your app, and you can wrap the request in a trace()
#         with trace("Routing example", group_id=conversation_id):
#             result = Runner.run_streamed(
#                 agent,
#                 input=inputs,
#             )
#             async for event in result.stream_events():
#                 if not isinstance(event, RawResponsesStreamEvent):
#                     continue
#                 data = event.data
#                 if isinstance(data, ResponseTextDeltaEvent):
#                     print(data.delta, end="", flush=True)
#                 elif isinstance(data, ResponseContentPartDoneEvent):
#                     print("\n")
#
#         inputs = result.to_input_list()
#         print("\n")
#
#         user_msg = input("Enter a message: ")
#         inputs.append({"content": user_msg, "role": "user"})
#         agent = result.current_agent
#
#
# if __name__ == "__main__":
#     asyncio.run(main())

# # agent as tool
# import asyncio
#
# from agents import Agent, ItemHelpers, MessageOutputItem, Runner, trace
#
# """
# This example shows the agents-as-tools pattern. The frontline agent receives a user message and
# then picks which agents to call, as tools. In this case, it picks from a set of translation
# agents.
# """
#
# spanish_agent = Agent(
#     name="spanish_agent",
#     instructions="You translate the user's message to Spanish",
#     handoff_description="An english to spanish translator",
# )
#
# french_agent = Agent(
#     name="french_agent",
#     instructions="You translate the user's message to French",
#     handoff_description="An english to french translator",
# )
#
# italian_agent = Agent(
#     name="italian_agent",
#     instructions="You translate the user's message to Italian",
#     handoff_description="An english to italian translator",
# )
#
# orchestrator_agent = Agent(
#     name="orchestrator_agent",
#     instructions=(
#         "You are a translation agent. You use the tools given to you to translate."
#         "If asked for multiple translations, you call the relevant tools in order."
#         "You never translate on your own, you always use the provided tools."
#     ),
#     tools=[
#         spanish_agent.as_tool(
#             tool_name="translate_to_spanish",
#             tool_description="Translate the user's message to Spanish",
#         ),
#         french_agent.as_tool(
#             tool_name="translate_to_french",
#             tool_description="Translate the user's message to French",
#         ),
#         italian_agent.as_tool(
#             tool_name="translate_to_italian",
#             tool_description="Translate the user's message to Italian",
#         ),
#     ],
# )
#
# synthesizer_agent = Agent(
#     name="synthesizer_agent",
#     instructions="You inspect translations, correct them if needed, and produce a final concatenated response.",
# )
#
#
# async def main():
#     msg = input("Hi! What would you like translated, and to which languages? ")
#
#     # Run the entire orchestration in a single trace
#     with trace("Orchestrator evaluator"):
#         orchestrator_result = await Runner.run(orchestrator_agent, msg)
#
#         for item in orchestrator_result.new_items:
#             if isinstance(item, MessageOutputItem):
#                 text = ItemHelpers.text_message_output(item)
#                 if text:
#                     print(f"  - Translation step: {text}")
#
#         synthesizer_result = await Runner.run(
#             synthesizer_agent, orchestrator_result.to_input_list()
#         )
#
#     print(f"\n\nFinal response:\n{synthesizer_result.final_output}")
#
#
# if __name__ == "__main__":
#     asyncio.run(main())

# import asyncio
#
# from agents import Agent, AgentUpdatedStreamEvent, ModelSettings, Runner, function_tool, trace
#
#
# @function_tool(
#     name_override="billing_status_checker",
#     description_override="Answer questions about customer billing status.",
# )
# def billing_status_checker(customer_id: str | None = None, question: str = "") -> str:
#     """Return a canned billing answer or a fallback when the question is unrelated."""
#     normalized = question.lower()
#     if "bill" in normalized or "billing" in normalized:
#         return f"This customer (ID: {customer_id})'s bill is $100"
#     return "I can only answer questions about billing."
#
#
# def handle_stream(event: AgentUpdatedStreamEvent) -> None:
#     """Print streaming events emitted by the nested billing agent."""
#     stream = event["event"]
#     tool_call = event.get("tool_call")
#     tool_call_info = tool_call.call_id if tool_call is not None else "unknown"
#     print(f"[stream] agent={event['agent'].name} call={tool_call_info} type={stream.type} {stream}")
#
#
# async def main() -> None:
#     with trace("Agents as tools streaming example"):
#         billing_agent = Agent(
#             name="Billing Agent",
#             instructions="You are a billing agent that answers billing questions.",
#             model_settings=ModelSettings(tool_choice="required"),
#             tools=[billing_status_checker],
#         )
#
#         billing_agent_tool = billing_agent.as_tool(
#             tool_name="billing_agent",
#             tool_description="You are a billing agent that answers billing questions.",
#             # on_stream=handle_stream,
#         )
#
#         main_agent = Agent(
#             name="Customer Support Agent",
#             instructions=(
#                 "You are a customer support agent. Always call the billing agent to answer billing "
#                 "questions and return the billing agent response to the user."
#             ),
#             tools=[billing_agent_tool],
#         )
#
#         result = await Runner.run(
#             main_agent,
#             "Hello, my customer ID is ABC123. How much is my bill for this month?",
#         )
#
#     print(f"\nFinal response:\n{result.final_output}")
#
#
# if __name__ == "__main__":
#     asyncio.run(main())


# # parallelize
# import asyncio
#
# from agents import Agent, ItemHelpers, Runner, trace
#
# """
# This example shows the parallelization pattern. We run the agent three times in parallel, and pick
# the best result.
# """
#
# spanish_agent = Agent(
#     name="spanish_agent",
#     instructions="You translate the user's message to Spanish",
# )
#
# translation_picker = Agent(
#     name="translation_picker",
#     instructions="You pick the best Spanish translation from the given options.",
# )
#
#
# async def main():
#     msg = input("Hi! Enter a message, and we'll translate it to Spanish.\n\n")
#
#     # Ensure the entire workflow is a single trace
#     with trace("Parallel translation"):
#         res_1, res_2, res_3 = await asyncio.gather(
#             Runner.run(
#                 spanish_agent,
#                 msg,
#             ),
#             Runner.run(
#                 spanish_agent,
#                 msg,
#             ),
#             Runner.run(
#                 spanish_agent,
#                 msg,
#             ),
#         )
#
#         outputs = [
#             ItemHelpers.text_message_outputs(res_1.new_items),
#             ItemHelpers.text_message_outputs(res_2.new_items),
#             ItemHelpers.text_message_outputs(res_3.new_items),
#         ]
#
#         translations = "\n\n".join(outputs)
#         print(f"\n\nTranslations:\n\n{translations}")
#
#         best_translation = await Runner.run(
#             translation_picker,
#             f"Input: {msg}\n\nTranslations:\n{translations}",
#         )
#
#     print("\n\n-----")
#
#     print(f"Best translation: {best_translation.final_output}")
#
#
# if __name__ == "__main__":
#     asyncio.run(main())



import asyncio

from pydantic import BaseModel

from agents import (
    Agent,
    GuardrailFunctionOutput,
    InputGuardrailTripwireTriggered,
    RunContextWrapper,
    Runner,
    TResponseInputItem,
    input_guardrail,
)

"""
This example shows how to use guardrails.

Guardrails are checks that run in parallel to the agent's execution.
They can be used to do things like:
- Check if input messages are off-topic
- Check that input messages don't violate any policies
- Take over control of the agent's execution if an unexpected input is detected

In this example, we'll setup an input guardrail that trips if the user is asking to do math homework.
If the guardrail trips, we'll respond with a refusal message.
"""


### 1. An agent-based guardrail that is triggered if the user is asking to do math homework
class MathHomeworkOutput(BaseModel):
    reasoning: str
    is_math_homework: bool


guardrail_agent = Agent(
    name="Guardrail check",
    instructions="Check if the user is asking you to do their math homework.",
    output_type=MathHomeworkOutput,
)


@input_guardrail
async def math_guardrail(
    context: RunContextWrapper[None], agent: Agent, input: str | list[TResponseInputItem]
) -> GuardrailFunctionOutput:
    """This is an input guardrail function, which happens to call an agent to check if the input
    is a math homework question.
    """
    result = await Runner.run(guardrail_agent, input, context=context.context)
    final_output = result.final_output

    return GuardrailFunctionOutput(
        output_info=final_output,
        tripwire_triggered=final_output.is_math_homework,
    )


### 2. The run loop


async def main():
    agent = Agent(
        name="Customer support agent",
        instructions="You are a customer support agent. You help customers with their questions.",
        input_guardrails=[math_guardrail],
    )

    input_data: list[TResponseInputItem] = []

    while True:
        user_input = input("Enter a message: ")
        input_data.append(
            {
                "role": "user",
                "content": user_input,
            }
        )

        try:
            result = await Runner.run(agent, input_data)
            print(result.final_output)
            # If the guardrail didn't trigger, we use the result as the input for the next run
            input_data = result.to_input_list()
        except InputGuardrailTripwireTriggered:
            # If the guardrail triggered, we instead add a refusal message to the input
            message = "Sorry, I can't help you with your math homework."
            print(message)
            input_data.append(
                {
                    "role": "assistant",
                    "content": message,
                }
            )

    # Sample run:
    # Enter a message: What's the capital of California?
    # The capital of California is Sacramento.
    # Enter a message: Can you help me solve for x: 2x + 5 = 11
    # Sorry, I can't help you with your math homework.


if __name__ == "__main__":
    asyncio.run(main())