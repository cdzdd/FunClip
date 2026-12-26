"""Tests for Ainestra Cloud routing through the OpenAI-compatible client."""

import os
import unittest
from unittest.mock import MagicMock, patch

from funclip.llm.openai_api import (
    AINESTRA_API_BASE,
    openai_call,
)


def _mock_completion(content="ok"):
    completion = MagicMock()
    completion.choices = [MagicMock()]
    completion.choices[0].message.content = content
    return completion


class TestAinestraRouting(unittest.TestCase):
    def test_ainestra_prefix_uses_ainestra_base_url(self):
        client = MagicMock()
        client.chat.completions.create.return_value = _mock_completion("clip plan")

        with patch("funclip.llm.openai_api.OpenAI", return_value=client) as openai_cls:
            result = openai_call(
                "ain-key",
                "ainestra/deepseek-v4-pro",
                "subtitle text",
                "find highlights",
            )

        self.assertEqual(result, "clip plan")
        openai_cls.assert_called_once_with(
            api_key="ain-key",
            base_url=AINESTRA_API_BASE,
        )
        call_kwargs = client.chat.completions.create.call_args[1]
        self.assertEqual(call_kwargs["model"], "deepseek-v4-pro")

    def test_ainestra_api_key_falls_back_to_env(self):
        client = MagicMock()
        client.chat.completions.create.return_value = _mock_completion()

        with patch.dict(os.environ, {"AINESTRA_API_KEY": "env-ain-key"}, clear=False):
            with patch("funclip.llm.openai_api.OpenAI", return_value=client) as openai_cls:
                openai_call("", "ainestra/deepseek-v4-pro", "text")

        openai_cls.assert_called_once_with(
            api_key="env-ain-key",
            base_url=AINESTRA_API_BASE,
        )
        call_kwargs = client.chat.completions.create.call_args[1]
        self.assertEqual(call_kwargs["model"], "deepseek-v4-pro")

    def test_ainestra_api_base_env_overrides(self):
        client = MagicMock()
        client.chat.completions.create.return_value = _mock_completion()

        with patch.dict(
            os.environ,
            {"AINESTRA_API_BASE": "https://gateway.example.com/v1"},
            clear=False,
        ):
            with patch("funclip.llm.openai_api.OpenAI", return_value=client) as openai_cls:
                openai_call("ain-key", "ainestra/gpt-5.6-sol", "text")

        openai_cls.assert_called_once_with(
            api_key="ain-key",
            base_url="https://gateway.example.com/v1",
        )

    def test_ainestra_route_slug_model_id_is_sent_unchanged(self):
        client = MagicMock()
        client.chat.completions.create.return_value = _mock_completion()

        with patch("funclip.llm.openai_api.OpenAI", return_value=client):
            openai_call("ain-key", "ainestra/claude-max/claude-fable-5", "text")

        call_kwargs = client.chat.completions.create.call_args[1]
        self.assertEqual(call_kwargs["model"], "claude-max/claude-fable-5")

    def test_empty_ainestra_model_raises(self):
        with self.assertRaises(ValueError):
            openai_call("key", "ainestra/", "text")

    def test_missing_ainestra_key_does_not_fall_back_to_openai_key(self):
        with patch.dict(
            os.environ,
            {"OPENAI_API_KEY": "openai-only-key"},
            clear=True,
        ):
            with patch("funclip.llm.openai_api.OpenAI") as openai_cls:
                with self.assertRaisesRegex(ValueError, "AINESTRA_API_KEY"):
                    openai_call("", "ainestra/deepseek-v4-pro", "text")

        openai_cls.assert_not_called()


if __name__ == "__main__":
    unittest.main()
