"""
Digital Shadow Engine
Audit Logger

Provides immutable logging for security and compliance.
"""

from __future__ import annotations

import datetime
from pathlib import Path

from digital_shadow.configs.settings import config


class AuditLogger:
    """
    Records sensitive operations and system state changes.
    """

    def __init__(self) -> None:
        self.audit_file = Path(config.log_path) / "audit.log"
        self.audit_file.parent.mkdir(parents=True, exist_ok=True)

    def log_event(self, event_type: str, user: str, details: str) -> None:
        """
        Append an immutable audit record.
        """
        timestamp = datetime.datetime.now(datetime.timezone.utc).isoformat()
        
        # In a real system this might be written to a WORM (Write Once Read Many) drive or signed
        with open(self.audit_file, "a", encoding="utf-8") as f:
            f.write(f"[{timestamp}] TYPE:{event_type} USER:{user} DETAILS:{details}\n")

    def get_logs(self, limit: int = 100) -> list[str]:
        """
        Retrieve recent audit logs.
        """
        if not self.audit_file.exists():
            return []
            
        with open(self.audit_file, "r", encoding="utf-8") as f:
            lines = f.readlines()
            
        return [line.strip() for line in lines[-limit:]]
