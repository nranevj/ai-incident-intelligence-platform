import asyncio

from app.core.config import get_settings
from app.llm.openai_client import create_openai_client


async def main():
    settings = get_settings()

    async with create_openai_client() as client:

        response = await client.responses.create(
            model=settings.openai_model,
            input="Explain HTTP 429 in one sentence.",
            max_output_tokens=100,
            store=False
        )

        print("Model:", response.model)
        print("Response:", response.output_text)

        if response.usage:
            print("Input tokens:", response.usage.input_tokens)
            print("Output tokens:", response.usage.output_tokens)
            print("Total tokens:", response.usage.total_tokens)


if __name__ == "__main__":
    asyncio.run(main())