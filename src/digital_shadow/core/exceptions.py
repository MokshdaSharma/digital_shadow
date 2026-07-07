"""
Digital Shadow Engine
Core Exceptions
"""

class DigitalShadowError(Exception):
    """Base exception for all Digital Shadow Engine errors."""
    pass

class ComponentError(DigitalShadowError):
    """Base exception for component related errors."""
    pass

class ComponentNotRegisteredError(ComponentError):
    """Raised when a required component is not registered in the engine."""
    pass

class ComponentAlreadyRegisteredError(ComponentError):
    """Raised when trying to register a component that already exists."""
    pass

class MemoryError(DigitalShadowError):
    """Base exception for memory operations."""
    pass

class KnowledgeGraphError(DigitalShadowError):
    """Base exception for knowledge graph operations."""
    pass

class LLMProviderError(DigitalShadowError):
    """Base exception for LLM provider errors."""
    pass

class AgentError(DigitalShadowError):
    """Base exception for agent-related errors."""
    pass