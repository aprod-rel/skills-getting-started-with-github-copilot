from urllib.parse import quote


def test_unregister_removes_existing_participant(client):
    # Arrange
    activity_name = "Gym Class"
    email = "john@mergington.edu"
    encoded_activity = quote(activity_name, safe="")

    # Act
    response = client.delete(f"/activities/{encoded_activity}/signup?email={email}")
    activities_response = client.get("/activities")
    activities_data = activities_response.json()

    # Assert
    assert response.status_code == 200
    assert response.json()["message"] == f"Unregistered {email} from {activity_name}"
    assert email not in activities_data[activity_name]["participants"]


def test_unregister_returns_404_for_missing_activity(client):
    # Arrange
    missing_activity = "Nonexistent Club"
    email = "student@mergington.edu"
    encoded_activity = quote(missing_activity, safe="")

    # Act
    response = client.delete(f"/activities/{encoded_activity}/signup?email={email}")

    # Assert
    assert response.status_code == 404
    assert response.json()["detail"] == "Activity not found"


def test_unregister_returns_404_for_non_participant(client):
    # Arrange
    activity_name = "Art Studio"
    email = "not.registered@mergington.edu"
    encoded_activity = quote(activity_name, safe="")

    # Act
    response = client.delete(f"/activities/{encoded_activity}/signup?email={email}")

    # Assert
    assert response.status_code == 404
    assert response.json()["detail"] == "Participant not found in this activity"


def test_unregister_returns_422_when_email_is_missing(client):
    # Arrange
    activity_name = "Science Olympiad"
    encoded_activity = quote(activity_name, safe="")

    # Act
    response = client.delete(f"/activities/{encoded_activity}/signup")

    # Assert
    assert response.status_code == 422
