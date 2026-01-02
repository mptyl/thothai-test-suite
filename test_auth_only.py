import pytest

def test_create_auth_state(auth_context):
    """
    Minimal test to create state.json file.
    This test just ensures authentication happens and state is saved.
    """
    print("\n[Auth] state.json created successfully!")
    assert auth_context is not None
