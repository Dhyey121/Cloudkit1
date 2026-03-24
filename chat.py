"""
Chat - Stateful conversation manager with memory and history.
"""

from typing import Optional, Iterator, List, Dict
from .client import ClaudeKit


class Chat:
    """
    A stateful chat session with automatic conversation memory.

    Maintains full message history so you don't have to manage it manually.

    Example:
        >>> from claudekit import ClaudeKit, Chat
        >>> ck = ClaudeKit()
        >>> chat = Chat(ck, system="You are a helpful Python tutor.")
        >>> print(chat.say("What is a list comprehension?"))
        >>> print(chat.say("Give me an example"))  # remembers context!
    """

    def __init__(
        self,
        client: ClaudeKit,
        system: Optional[str] = None,
        max_history: Optional[int] = None,
    ):
        """
        Initialize a Chat session.

        Args:
            client: A ClaudeKit instance.
            system: System prompt for the conversation.
            max_history: Max number of messages to keep (None = unlimited).
        """
        self.client = client
        self.system = system
        self.max_history = max_history
        self.history: List[Dict[str, str]] = []

    def say(self, message: str, max_tokens: Optional[int] = None) -> str:
        """
        Send a message and get a reply. History is updated automatically.

        Args:
            message: Your message.
            max_tokens: Override max tokens for this turn.

        Returns:
            The assistant's reply as a string.
        """
        self.history.append({"role": "user", "content": message})
        self._trim_history()

        response = self.client._call_with_retry(
            messages=self.history,
            system=self.system,
            max_tokens=max_tokens,
        )
        reply = response.content[0].text
        self.history.append({"role": "assistant", "content": reply})
        return reply

    def stream(self, message: str, max_tokens: Optional[int] = None) -> Iterator[str]:
        """
        Send a message and stream the reply token by token.

        Args:
            message: Your message.
            max_tokens: Override max tokens for this turn.

        Yields:
            Text chunks as they arrive.

        Example:
            >>> for chunk in chat.stream("Explain recursion"):
            ...     print(chunk, end="", flush=True)
        """
        self.history.append({"role": "user", "content": message})
        self._trim_history()

        kwargs = {
            "model": self.client.model,
            "max_tokens": max_tokens or self.client.max_tokens,
            "messages": self.history,
        }
        if self.system:
            kwargs["system"] = self.system

        full_reply = []
        with self.client.client.messages.stream(**kwargs) as stream:
            for text in stream.text_stream:
                full_reply.append(text)
                yield text

        self.history.append({"role": "assistant", "content": "".join(full_reply)})

    def reset(self):
        """Clear all conversation history."""
        self.history = []

    def _trim_history(self):
        """Keep history within max_history limit (preserve pairs)."""
        if self.max_history and len(self.history) > self.max_history:
            self.history = self.history[-self.max_history:]

    @property
    def message_count(self) -> int:
        """Number of messages in history."""
        return len(self.history)

    def __repr__(self):
        return f"<Chat messages={self.message_count} model={self.client.model}>"
