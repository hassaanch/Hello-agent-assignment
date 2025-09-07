from agents import Agent, Runner, AsyncOpenAI, set_default_openai_api, set_tracing_disabled, OpenAIChatCompletionsModel
from dotenv import load_dotenv
import os

def main():
    load_dotenv()

    external_client = AsyncOpenAI(base_url="https://generativelanguage.googleapis.com/v1beta/openai/",api_key=os.getenv("GEMINI_API_KEY"))

    set_default_openai_api(external_client)
    set_tracing_disabled(True)

    model = OpenAIChatCompletionsModel(model="gemini-2.5-flash", openai_client=external_client)
    agent = Agent(name="SimpleAgent",model=model,instructions="You are a concise assistant that greets the user in a single short sentence.")
    result = Runner.run_sync(agent,"Say hello in one short sentence.")
    print(result.final_output)

if __name__ == "__main__":
    main()