"""
Digital Shadow Engine
Plugin Manager

Handles dynamic loading and registration of plugins.
"""

from __future__ import annotations

import importlib
import os
import sys
from typing import Any
from typing import Dict

from digital_shadow.configs.logging import logger
from digital_shadow.core.base_component import BaseComponent
from digital_shadow.core.exceptions import ComponentError


class PluginManager:
    """
    Dynamically loads components from plugin directories.
    """

    def __init__(self, plugin_dir: str = "plugins") -> None:
        self.plugin_dir = plugin_dir
        self.loaded_plugins: Dict[str, Any] = {}

    def discover_and_load(self) -> list[BaseComponent]:
        """
        Scan the plugin directory, import modules, and instantiate BaseComponent subclasses.
        """
        components: list[BaseComponent] = []

        if not os.path.exists(self.plugin_dir):
            logger.warning(f"Plugin directory '{self.plugin_dir}' does not exist.")
            return components

        sys.path.insert(0, self.plugin_dir)

        for item in os.listdir(self.plugin_dir):
            if item.startswith("__") or item.startswith("."):
                continue

            path = os.path.join(self.plugin_dir, item)
            module_name = None

            if os.path.isdir(path) and os.path.exists(os.path.join(path, "__init__.py")):
                module_name = item
            elif os.path.isfile(path) and item.endswith(".py"):
                module_name = item[:-3]

            if module_name:
                try:
                    module = importlib.import_module(module_name)
                    self.loaded_plugins[module_name] = module
                    components.extend(self._extract_components(module))
                    logger.info(f"Loaded plugin module: {module_name}")
                except Exception as e:
                    logger.error(f"Failed to load plugin {module_name}: {e}")

        sys.path.pop(0)
        return components

    def _extract_components(self, module: Any) -> list[BaseComponent]:
        """
        Find classes inheriting from BaseComponent in the module.
        """
        components = []
        for attr_name in dir(module):
            attr = getattr(module, attr_name)
            if (
                isinstance(attr, type)
                and issubclass(attr, BaseComponent)
                and attr is not BaseComponent
            ):
                try:
                    instance = attr()
                    components.append(instance)
                except Exception as e:
                    raise ComponentError(f"Failed to instantiate {attr_name}: {e}")
        return components