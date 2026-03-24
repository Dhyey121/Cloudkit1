"""
PromptTemplate - Jinja2-style prompt templating for reusable prompts.
"""

import re
from typing import Any, Dict


class PromptTemplate:
    """
    A simple prompt template with variable substitution.

    Uses {variable} syntax for placeholders.

    Example:
        >>> from claudekit import PromptTemplate
        >>> template = PromptTemplate(
        ...     "Summarize the following {language} code:\\n\\n{code}"
        ... )
        >>> prompt = template.render(language="Python", code="print('hello')")
        >>> print(prompt)
        Summarize the following Python code:
        
        print('hello')
    """

    def __init__(self, template: str):
        """
        Initialize with a template string.

        Args:
            template: Template string with {variable} placeholders.
        """
        self.template = template
        self._variables = self._extract_variables()

    def render(self, **kwargs: Any) -> str:
        """
        Render the template with provided variables.

        Args:
            **kwargs: Variable values to substitute.

        Returns:
            The rendered prompt string.

        Raises:
            ValueError: If required variables are missing.
        """
        missing = self._variables - set(kwargs.keys())
        if missing:
            raise ValueError(f"Missing template variables: {missing}")

        result = self.template
        for key, value in kwargs.items():
            result = result.replace(f"{{{key}}}", str(value))
        return result

    def _extract_variables(self) -> set:
        """Extract all {variable} names from the template."""
        return set(re.findall(r"\{(\w+)\}", self.template))

    @property
    def variables(self) -> set:
        """Return the set of variables in this template."""
        return self._variables.copy()

    def __repr__(self):
        preview = self.template[:50] + "..." if len(self.template) > 50 else self.template
        return f"<PromptTemplate variables={self._variables} preview='{preview}'>"


# --- Built-in useful templates ---

SUMMARIZE = PromptTemplate(
    "Summarize the following text in {style} style:\n\n{text}"
)

TRANSLATE = PromptTemplate(
    "Translate the following text from {source_lang} to {target_lang}:\n\n{text}"
)

CODE_REVIEW = PromptTemplate(
    "Review the following {language} code for bugs, style issues, and improvements:\n\n```{language}\n{code}\n```"
)

EXPLAIN_CODE = PromptTemplate(
    "Explain the following {language} code to a {audience} developer:\n\n```{language}\n{code}\n```"
)

QA = PromptTemplate(
    "Answer the following question based only on this context:\n\nContext: {context}\n\nQuestion: {question}"
)
