"""
Tests for ClaudeKit.
Run with: pytest tests/
"""

import pytest
from claudekit.template import PromptTemplate, SUMMARIZE, CODE_REVIEW
from claudekit.utils import (
    estimate_tokens,
    count_messages_tokens,
    truncate_messages,
    format_usage,
)


# --- Template Tests ---

class TestPromptTemplate:
    def test_basic_render(self):
        t = PromptTemplate("Hello, {name}!")
        assert t.render(name="World") == "Hello, World!"

    def test_multiple_variables(self):
        t = PromptTemplate("Translate {text} from {src} to {dst}")
        result = t.render(text="hello", src="English", dst="French")
        assert result == "Translate hello from English to French"

    def test_missing_variable_raises(self):
        t = PromptTemplate("Hello, {name}!")
        with pytest.raises(ValueError, match="Missing template variables"):
            t.render()

    def test_variables_property(self):
        t = PromptTemplate("{a} and {b}")
        assert t.variables == {"a", "b"}

    def test_extra_kwargs_ignored(self):
        t = PromptTemplate("Hello, {name}!")
        result = t.render(name="Alice", extra="ignored")
        assert result == "Hello, Alice!"

    def test_builtin_summarize(self):
        result = SUMMARIZE.render(style="bullet points", text="A long document.")
        assert "bullet points" in result
        assert "A long document." in result

    def test_builtin_code_review(self):
        result = CODE_REVIEW.render(language="Python", code="x = 1")
        assert "Python" in result
        assert "x = 1" in result


# --- Utility Tests ---

class TestUtils:
    def test_estimate_tokens_basic(self):
        # ~4 chars per token
        assert estimate_tokens("abcd") == 1
        assert estimate_tokens("a" * 40) == 10

    def test_estimate_tokens_minimum(self):
        assert estimate_tokens("hi") >= 1

    def test_count_messages_tokens(self):
        messages = [
            {"role": "user", "content": "a" * 40},
            {"role": "assistant", "content": "b" * 40},
        ]
        assert count_messages_tokens(messages) == 20

    def test_truncate_messages_no_truncation_needed(self):
        messages = [{"role": "user", "content": "hi"}]
        result = truncate_messages(messages, max_tokens=1000)
        assert result == messages

    def test_truncate_messages_removes_old(self):
        messages = [
            {"role": "user", "content": "a" * 400},
            {"role": "assistant", "content": "b" * 400},
            {"role": "user", "content": "c" * 400},
            {"role": "assistant", "content": "d" * 400},
        ]
        result = truncate_messages(messages, max_tokens=50)
        assert count_messages_tokens(result) <= 50

    def test_truncate_keeps_first(self):
        messages = [
            {"role": "user", "content": "system context " * 5},
            {"role": "user", "content": "a" * 400},
            {"role": "assistant", "content": "b" * 400},
        ]
        result = truncate_messages(messages, max_tokens=30, keep_first=1)
        assert result[0] == messages[0]

    def test_format_usage(self):
        result = format_usage(100, 50)
        assert "100" in result
        assert "50" in result
        assert "150" in result
