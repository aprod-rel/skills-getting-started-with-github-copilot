from copy import deepcopy

import pytest
from fastapi.testclient import TestClient

from src import app as app_module


@pytest.fixture
def client():
    return TestClient(app_module.app)


@pytest.fixture(autouse=True)
def reset_activities_state():
    # Arrange: snapshot current in-memory state before each test.
    original_activities = deepcopy(app_module.activities)

    yield

    # Assert/cleanup: restore in-memory state so tests remain isolated.
    app_module.activities.clear()
    app_module.activities.update(deepcopy(original_activities))
