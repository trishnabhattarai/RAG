from nemoguardrails import Guardrails, RailsConfig
from nemoguardrails.rails.llm.options import RailStatus

config_file_configuration= RailsConfig.from_path("config")

guardrails_object= Guardrails(config_file_configuration)

async def input_guard_test(user_prompt):
    result= await guardrails_object.check_async(
        message=[
            {
                "role": "user",
                "content": user_prompt
            }
        ]
    )
    return result.status