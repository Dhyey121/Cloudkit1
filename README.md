# 🤖 ClaudeKit

**A powerful Python toolkit for the Anthropic Claude API.**

ClaudeKit wraps the official `anthropic` Python SDK with batteries-included features that developers actually need: conversation memory, streaming, prompt templates, automatic retry logic, and token utilities.

[![PyPI version](https://badge.fury.io/py/claudekit.svg)](https://badge.fury.io/py/claudekit)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Tests](https://github.com/yourusername/claudekit/actions/workflows/test.yml/badge.svg)](https://github.com/yourusername/claudekit/actions)

---

## ✨ Features

- 💬 **Stateful Chat** — automatic conversation memory, no manual history management
- 🌊 **Streaming** — first-class streaming support on both one-shot and chat sessions
- 🔁 **Retry Logic** — exponential backoff on rate limits and server errors
- 📝 **Prompt Templates** — reusable `{variable}` templates with built-ins (summarize, code review, translate, QA)
- 📊 **Token Utilities** — estimate, count, truncate, and format token usage
- 🔢 **Usage Tracking** — total input/output token counts across all API calls

---

## 📦 Installation

```bash
pip install claudekit
```

Set your API key:
```bash
export ANTHROPIC_API_KEY=your-key-here
```

---

## 🚀 Quick Start

### Simple completion

```python
from claudekit import ClaudeKit

ck = ClaudeKit()
response = ck.complete("What are the benefits of open source?")
print(response.content[0].text)
```

### Stateful chat with memory

```python
from claudekit import ClaudeKit, Chat

ck = ClaudeKit()
chat = Chat(ck, system="You are a helpful Python tutor.")

print(chat.say("What is a list comprehension?"))
print(chat.say("Show me an example."))  # ✅ remembers the previous message!
```

### Streaming

```python
for chunk in ck.stream("Tell me a story about a robot"):
    print(chunk, end="", flush=True)

# Also works in Chat sessions:
for chunk in chat.stream("Explain decorators"):
    print(chunk, end="", flush=True)
```

### Prompt Templates

```python
from claudekit import PromptTemplate
from claudekit.template import CODE_REVIEW, SUMMARIZE, TRANSLATE

# Use a built-in template
prompt = CODE_REVIEW.render(language="Python", code="def add(a,b): return a+b")
response = ck.complete(prompt)

# Or create your own
my_template = PromptTemplate("Write a {tone} email about {topic}.")
prompt = my_template.render(tone="professional", topic="project deadline")
```

### Token Utilities

```python
from claudekit.utils import estimate_tokens, truncate_messages, format_usage

# Estimate tokens before sending
tokens = estimate_tokens("This is my prompt text")

# Truncate a long history to fit a token budget
trimmed = truncate_messages(chat.history, max_tokens=4000, keep_first=1)

# Format usage nicely
print(format_usage(120, 85))
# → "Tokens: 120 in / 85 out / 205 total"

# Or get usage from the client
print(ck.usage_summary)
# → {'input_tokens': 120, 'output_tokens': 85, 'total_tokens': 205}
```

---

## 📖 API Reference

### `ClaudeKit(api_key, model, max_tokens, max_retries, retry_delay)`

The main client. All parameters are optional and have sensible defaults.

| Parameter | Default | Description |
|-----------|---------|-------------|
| `api_key` | env var | Anthropic API key |
| `model` | `claude-opus-4-5` | Model to use |
| `max_tokens` | `1024` | Max tokens per response |
| `max_retries` | `3` | Retry attempts on failure |
| `retry_delay` | `1.0` | Base delay for backoff (seconds) |

### `Chat(client, system, max_history)`

Stateful conversation manager.

| Parameter | Default | Description |
|-----------|---------|-------------|
| `client` | required | A `ClaudeKit` instance |
| `system` | `None` | System prompt |
| `max_history` | `None` | Max messages to remember (None = unlimited) |

### Built-in Templates

| Template | Variables |
|----------|-----------|
| `SUMMARIZE` | `text`, `style` |
| `TRANSLATE` | `text`, `source_lang`, `target_lang` |
| `CODE_REVIEW` | `code`, `language` |
| `EXPLAIN_CODE` | `code`, `language`, `audience` |
| `QA` | `context`, `question` |

---

## 🧪 Running Tests

```bash
pip install -e ".[dev]"
pytest
```

---

## 🤝 Contributing

Contributions are welcome! See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

---

## 📄 License

MIT — see [LICENSE](LICENSE) for details.
