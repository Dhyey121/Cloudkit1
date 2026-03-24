"""
ClaudeKit Examples
==================

Run any example by setting your API key:
    export ANTHROPIC_API_KEY=your-key-here
    python examples/examples.py
"""

from claudekit import ClaudeKit, Chat, PromptTemplate
from claudekit.template import CODE_REVIEW, SUMMARIZE
from claudekit.utils import format_usage


# ──────────────────────────────────────────────
# Example 1: Simple one-shot completion
# ──────────────────────────────────────────────
def example_simple():
    print("=" * 50)
    print("Example 1: Simple Completion")
    print("=" * 50)

    ck = ClaudeKit()
    response = ck.complete("What are 3 benefits of open source software?")
    print(response.content[0].text)
    print(format_usage(**ck.usage_summary))


# ──────────────────────────────────────────────
# Example 2: Multi-turn chat with memory
# ──────────────────────────────────────────────
def example_chat():
    print("\n" + "=" * 50)
    print("Example 2: Chat with Memory")
    print("=" * 50)

    ck = ClaudeKit()
    chat = Chat(ck, system="You are a concise Python tutor. Keep answers short.")

    reply1 = chat.say("What is a decorator in Python?")
    print(f"Q: What is a decorator?\nA: {reply1}\n")

    reply2 = chat.say("Show me a simple example of one.")
    print(f"Q: Show me a simple example.\nA: {reply2}\n")

    print(f"Messages in history: {chat.message_count}")


# ──────────────────────────────────────────────
# Example 3: Streaming response
# ──────────────────────────────────────────────
def example_streaming():
    print("\n" + "=" * 50)
    print("Example 3: Streaming")
    print("=" * 50)

    ck = ClaudeKit()
    print("Streaming response: ", end="", flush=True)
    for chunk in ck.stream("Count from 1 to 5 slowly, one number per line."):
        print(chunk, end="", flush=True)
    print()


# ──────────────────────────────────────────────
# Example 4: Prompt templates
# ──────────────────────────────────────────────
def example_templates():
    print("\n" + "=" * 50)
    print("Example 4: Prompt Templates")
    print("=" * 50)

    ck = ClaudeKit()

    # Built-in code review template
    code = """
def fib(n):
    if n <= 1: return n
    return fib(n-1) + fib(n-2)
"""
    prompt = CODE_REVIEW.render(language="Python", code=code)
    response = ck.complete(prompt)
    print("Code Review:")
    print(response.content[0].text)

    # Custom template
    joke_template = PromptTemplate("Tell me a {style} joke about {topic}.")
    prompt2 = joke_template.render(style="dad", topic="open source software")
    response2 = ck.complete(prompt2)
    print("\nDad Joke:")
    print(response2.content[0].text)


if __name__ == "__main__":
    example_simple()
    example_chat()
    example_streaming()
    example_templates()
