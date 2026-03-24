"""
ClaudeKit - A powerful Python toolkit for the Anthropic Claude API.

Features:
- Simple chat interface with conversation memory
- Streaming support
- Retry logic with exponential backoff
- Prompt templating
- Token estimation
- Async support
"""

from .client import ClaudeKit
from .chat import Chat
from .template import PromptTemplate
from .utils import estimate_tokens, count_messages_tokens

__version__ = "0.1.0"
__author__ = "Your Name"
__all__ = ["ClaudeKit", "Chat", "PromptTemplate", "estimate_tokens", "count_messages_tokens"]
