import copy
import pytest
from fastapi.testclient import TestClient
import src.app as app_module


# Keep an original snapshot to reset in-memory state between tests
_ORIGINAL_ACTIVITIES = copy.deepcopy(app_module.activities)


@pytest.fixture
def client():
    """Provide a TestClient for the FastAPI `app`."""
    with TestClient(app_module.app) as c:
        yield c


@pytest.fixture(autouse=True)
def reset_activities():
    """Reset the in-memory `activities` dict before each test."""
    app_module.activities = copy.deepcopy(_ORIGINAL_ACTIVITIES)
    yield
    app_module.activities = copy.deepcopy(_ORIGINAL_ACTIVITIES)
