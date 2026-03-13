"""Unit tests for Pumpline core logic."""
from src.core.app import PumplineApp

def test_add_and_list_providers() -> None:
    """Test adding and retrieving providers."""
    app = PumplineApp()
    assert app.list_providers() == []
    app.add_provider("ClearWater Septic")
    assert "ClearWater Septic" in app.list_providers()

def test_log_maintenance() -> None:
    """Test logging property maintenance."""
    app = PumplineApp()
    app.log_maintenance("prop_123", "Pumped 1000 gal")
    assert app.ledgers["prop_123"] == ["Pumped 1000 gal"]
