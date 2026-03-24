"""
Utility functions for ClaudeKit.
"""

from typing import List, Dict


def estimate_tokens(text: str) -> int:
    """
    Roughly estimate the number of tokens in a string.

    Uses the ~4 characters per token heuristic.
    For exact counts, use the actual API response's usage field.

    Args:
        text: The text to estimate.

    Returns:
        Estimated token count.

    Example:
        >>> estimate_tokens("Hello, world!")
        4
    """
    return max(1, len(text) // 4)


def count_messages_tokens(messages: List[Dict[str, str]]) -> int:
    """
    Estimate total tokens across a list of messages.

    Args:
        messages: List of {"role": ..., "content": ...} dicts.

    Returns:
        Total estimated token count.
    """
    return sum(estimate_tokens(m.get("content", "")) for m in messages)


def truncate_messages(
    messages: List[Dict[str, str]],
    max_tokens: int,
    keep_first: int = 0,
) -> List[Dict[str, str]]:
    """
    Truncate a message list to fit within a token budget.

    Removes messages from the middle, preserving the most recent ones
    and optionally keeping the first N messages (e.g. a system context message).

    Args:
        messages: List of message dicts.
        max_tokens: Token budget to fit within.
        keep_first: Number of messages from the start to always preserve.

    Returns:
        Truncated message list.

    Example:
        >>> truncated = truncate_messages(history, max_tokens=4000, keep_first=1)
    """
    if count_messages_tokens(messages) <= max_tokens:
        return messages

    preserved = messages[:keep_first]
    rest = messages[keep_first:]

    while rest and count_messages_tokens(preserved + rest) > max_tokens:
        rest.pop(0)

    return preserved + rest


def format_usage(input_tokens: int, output_tokens: int) -> str:
    """
    Format token usage as a human-readable string.

    Args:
        input_tokens: Number of input tokens.
        output_tokens: Number of output tokens.

    Returns:
        Formatted string like "Tokens: 120 in / 85 out / 205 total"
    """
    total = input_tokens + output_tokens
    return f"Tokens: {input_tokens} in / {output_tokens} out / {total} total"
