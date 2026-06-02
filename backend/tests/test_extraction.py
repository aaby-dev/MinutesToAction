from unittest.mock import patch, MagicMock
import pytest
from app.services.extraction import extract_action_items


@pytest.mark.asyncio
async def test_extraction_happy_path():
    mock_block = MagicMock()
    mock_block.type = "tool_use"
    mock_block.name = "record_action_items"
    mock_block.input = {
        "items": [
            {"description": "Prepare the report", "owner": "John", "due_date": "2026-06-10"}
        ]
    }
    mock_response = MagicMock()
    mock_response.content = [mock_block]

    with patch("app.services.extraction.settings") as mock_settings, \
         patch("app.services.extraction.anthropic.Anthropic") as MockClient:
        mock_settings.anthropic_api_key = "test-key"
        MockClient.return_value.messages.create.return_value = mock_response
        result = await extract_action_items("John will prepare the report by June 10.")

    assert len(result) == 1
    assert result[0]["description"] == "Prepare the report"
    assert result[0]["owner"] == "John"


@pytest.mark.asyncio
async def test_extraction_empty_result():
    mock_block = MagicMock()
    mock_block.type = "tool_use"
    mock_block.name = "record_action_items"
    mock_block.input = {"items": []}
    mock_response = MagicMock()
    mock_response.content = [mock_block]

    with patch("app.services.extraction.settings") as mock_settings, \
         patch("app.services.extraction.anthropic.Anthropic") as MockClient:
        mock_settings.anthropic_api_key = "test-key"
        MockClient.return_value.messages.create.return_value = mock_response
        result = await extract_action_items("Today we discussed the company picnic.")

    assert result == []


@pytest.mark.asyncio
async def test_extraction_api_error_raises():
    with patch("app.services.extraction.settings") as mock_settings, \
         patch("app.services.extraction.anthropic.Anthropic") as MockClient:
        mock_settings.anthropic_api_key = "test-key"
        MockClient.return_value.messages.create.side_effect = Exception("API error")
        with pytest.raises(Exception, match="API error"):
            await extract_action_items("Some notes.")


@pytest.mark.asyncio
async def test_extraction_missing_api_key_raises():
    with patch("app.services.extraction.settings") as mock_settings:
        mock_settings.anthropic_api_key = ""
        with pytest.raises(ValueError, match="ANTHROPIC_API_KEY"):
            await extract_action_items("Some notes.")
