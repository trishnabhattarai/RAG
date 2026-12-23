
from pathlib import Path

from dotenv import load_dotenv
from nemoguardrails import Guardrails, RailsConfig
from nemoguardrails.rails.llm.options import RailStatus


# Step 1: Get the current file directory
BASE_DIR = Path(__file__).resolve().parent


# Step 2: Load environment variables
ENV_FILE = BASE_DIR / ".env"
load_dotenv(ENV_FILE)


# Step 3: Locate the configuration directory
CONFIG_DIR = BASE_DIR / "config"


# Step 4: Load NeMo Guardrails configuration
config_file_configuration = RailsConfig.from_path(
    str(CONFIG_DIR)
)


# Step 5: Initialize Guardrails
guardrails_object = Guardrails(config_file_configuration)


# Step 6: Input moderation function
async def input_guard_test(user_prompt: str):

    result = await guardrails_object.check_async(
        messages=[
            {
                "role": "user",
                "content": user_prompt
            }
        ]
    )

    if result.status == RailStatus.PASSED:
        return "PASSED"

    elif result.status == RailStatus.BLOCKED:
        return "BLOCKED"

    else:
        return "MODIFIED"
