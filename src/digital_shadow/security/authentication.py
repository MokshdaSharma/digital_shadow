"""
Digital Shadow Engine
Authentication

Handles basic token validation for API endpoints.
"""

from __future__ import annotations

import os
from fastapi import HTTPException
from fastapi import Security
from fastapi.security import APIKeyHeader

# In production, this should be a robust Auth2 or JWT system
API_KEY_HEADER = APIKeyHeader(name="X-API-Key", auto_error=True)

def verify_api_key(api_key: str = Security(API_KEY_HEADER)) -> bool:
    """
    Validate the incoming API key.
    """
    expected_key = os.getenv("DSE_API_KEY", "default-dev-key")
    
    if api_key != expected_key:
        raise HTTPException(
            status_code=403,
            detail="Invalid API Key provided."
        )
        
    return True
