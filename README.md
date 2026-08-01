# langchain-pydantic

A minimal example combining [LangChain](https://python.langchain.com/) agents with [Pydantic](https://docs.pydantic.dev/) structured output, using an OpenRouter-hosted model.

## What it does

- Configures `ChatOpenAI` to call an OpenRouter model (`openai/gpt-oss-20b:free`) via OpenRouter's OpenAI-compatible API.
- Defines a `calculator` tool that evaluates a math expression.
- Builds an agent (`create_agent`) with that tool and asks it to compute `45*39`.
- Parses the agent's final answer into a structured `MathAnswer` Pydantic model (`question` + `answer` fields) using `with_structured_output`.

## Setup

1. Install [uv](https://docs.astral.sh/uv/) and sync dependencies:

   ```bash
   uv sync
   ```

2. Create a `.env` file in the project root with your OpenRouter API key:

   ```
   OPENROUTER_API_KEY=your_key_here
   ```

## Usage

```bash
uv run main.py
```

This prints the agent's raw answer, the parsed `MathAnswer` object, and its `question`/`answer` fields.

## Requirements

- Python >= 3.14
- An [OpenRouter](https://openrouter.ai/) API key
