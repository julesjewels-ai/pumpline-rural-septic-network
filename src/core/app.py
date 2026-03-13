"""Core application logic for Pumpline Rural Septic Network."""
from typing import List, Dict

class PumplineApp:
    """Main business logic class managing the septic network."""
    def __init__(self) -> None:
        self.providers: List[str] = []
        self.ledgers: Dict[str, List[str]] = {}

    def add_provider(self, name: str) -> None:
        """Add a verified provider to the network."""
        if name not in self.providers:
            self.providers.append(name)

    def list_providers(self) -> List[str]:
        """Return a list of all verified providers."""
        return self.providers

    def log_maintenance(self, property_id: str, record: str) -> None:
        """Log a maintenance record for a specific property."""
        if property_id not in self.ledgers:
            self.ledgers[property_id] = []
        self.ledgers[property_id].append(record)
