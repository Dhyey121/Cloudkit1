"""
ClaudeKit core client with retry logic, streaming, and model management.
"""

import time
from typing import Optional, Iterator, Union

try:
    import anthropic
except ImportError:
    anthropic = None  # type: ignore
from .utils import estimate_tokens


DEFAULT_MODEL = "claude-opus-4-5"
DEFAULT_MAX_TOKENS = 1024


class ClaudeKit:
    """
    Main client for interacting with the Anthropic Claude API.

    Features:
    - Automatic retry with exponential backoff
    - Streaming support
    - Token usage tracking
    - Simple one-shot completions

    Example:
        >>> from claudekit import ClaudeKit
        >>> ck = ClaudeKit(api_key="your-key")
        >>> response = ck.complete("What is 2+2?")
        >>> print(response.text)
    """

    def __init__(
        self,
        api_key: Optional[str] = None,
        model: str = DEFAULT_MODEL,
        max_tokens: int = DEFAULT_MAX_TOKENS,
        max_retries: int = 3,
        retry_delay: float = 1.0,
    ):
        """
        Initialize ClaudeKit.

        Args:
            api_key: Anthropic API key. Defaults to ANTHROPIC_API_KEY env var.
            model: Claude model to use.
            max_tokens: Maximum tokens in the response.
            max_retries: Number of retry attempts on failure.
            retry_delay: Base delay (seconds) between retries (exponential backoff).
        """
        self.client = anthropic.Anthropic(api_key=api_key) if api_key else anthropic.Anthropic()
        self.model = model
        self.max_tokens = max_tokens
        self.max_retries = max_retries
        self.retry_delay = retry_delay
        self.total_input_tokens = 0
        self.total_output_tokens = 0

    def complete(
        self,
        prompt: str,
        system: Optional[str] = None,
        max_tokens: Optional[int] = None,
    ) -> anthropic.types.Message:
        """
        Send a single prompt and get a response.

        Args:
            prompt: The user message.
            system: Optional system prompt.
            max_tokens: Override default max_tokens for this call.

        Returns:
            Anthropic Message object.
        """
        messages = [{"role": "user", "content": prompt}]
        return self._call_with_retry(messages, system=system, max_tokens=max_tokens)

    def stream(
        self,
        prompt: str,
        system: Optional[str] = None,
        max_tokens: Optional[int] = None,
    ) -> Iterator[str]:
        """
        Stream a response token by token.

        Args:
            prompt: The user message.
            system: Optional system prompt.
            max_tokens: Override default max_tokens.

        Yields:
            Text chunks as they stream in.

        Example:
            >>> for chunk in ck.stream("Tell me a story"):
            ...     print(chunk, end="", flush=True)
        """
        kwargs = {
            "model": self.model,
            "max_tokens": max_tokens or self.max_tokens,
            "messages": [{"role": "user", "content": prompt}],
        }
        if system:
            kwargs["system"] = system

        with self.client.messages.stream(**kwargs) as stream:
            for text in stream.text_stream:
                yield text

    def _call_with_retry(
        self,
        messages: list,
        system: Optional[str] = None,
        max_tokens: Optional[int] = None,
    ) -> anthropic.types.Message:
        """Internal method: call API with exponential backoff retry."""
        kwargs = {
            "model": self.model,
            "max_tokens": max_tokens or self.max_tokens,
            "messages": messages,
        }
        if system:
            kwargs["system"] = system

        last_error = None
        for attempt in range(self.max_retries):
            try:
                response = self.client.messages.create(**kwargs)
                self.total_input_tokens += response.usage.input_tokens
                self.total_output_tokens += response.usage.output_tokens
                return response
            except anthropic.RateLimitError as e:
                last_error = e
                wait = self.retry_delay * (2 ** attempt)
                time.sleep(wait)
            except anthropic.APIStatusError as e:
                if e.status_code >= 500:
                    last_error = e
                    wait = self.retry_delay * (2 ** attempt)
                    time.sleep(wait)
                else:
                    raise

        raise last_error

    @property
    def usage_summary(self) -> dict:
        """Return total token usage across all calls."""
        return {
            "input_tokens": self.total_input_tokens,
            "output_tokens": self.total_output_tokens,
            "total_tokens": self.total_input_tokens + self.total_output_tokens,
        }
