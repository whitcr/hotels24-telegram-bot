"""Shared singletons."""
from .api import CabinetApi

# One shared HTTP client for the whole bot; closed on shutdown in main.py.
api = CabinetApi()
