"""Tests for PerplexitySDK.search() parameter handling."""

from unittest.mock import Mock, patch

from pplx_research.sdk import PerplexitySDK, SearchMode


class TestSearch:
    """search() must forward query positionally and not duplicate it."""

    @patch("pplx_research.sdk.requests.post")
    def test_search_does_not_duplicate_query(self, mock_post):
        """Regression: search() used to pass `query` both positionally and as a
        kwarg to chat(), raising TypeError. It should return a normal result."""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            "choices": [{"message": {"content": "ok"}}],
            "citations": ["https://example.com"],
        }
        mock_post.return_value = mock_response

        sdk = PerplexitySDK(api_key="test-key")
        result = sdk.search("python typing", recency="week")

        assert "error" not in result
        assert result["choices"][0]["message"]["content"] == "ok"

        # The request payload carries the query in messages and the search
        # filters, but no stray top-level "query"/"limit" keys.
        payload = mock_post.call_args.kwargs["json"]
        assert payload["messages"] == [{"role": "user", "content": "python typing"}]
        assert payload["search_mode"] == SearchMode.WEB.value
        assert payload["search_recency_filter"] == "week"
        assert "query" not in payload
        assert "limit" not in payload
