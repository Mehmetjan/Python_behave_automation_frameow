from behave import given, when, then
import requests

BASE_URL = "https://apichallenges.eviltester.com"

@given("The API challenges server is available")
def step_impl(context):
    response = requests.get(f"{BASE_URL}/heartbeat")
    assert response.status_code == 204, f"Server down! Status: {response.status_code}"

@when("I create a new challenger tracking session")
def step_impl(context):
    response = requests.post(f"{BASE_URL}/challenger")
    context.challenger_token = response.headers.get("X-CHALLENGER")
    assert context.challenger_token is not None, "Failed to get challenger token"

@when('I POST a new todo item with title "{title}" and description "{description}"')
def step_impl(context, title, description):
    headers = {
        "X-CHALLENGER": context.challenger_token,
        "Content-Type": "application/json"
    }
    # Store our sent payload in context so we can compare it later in assertions
    context.sent_payload = {
        "title": title,
        "doneStatus": False,
        "description": description
    }
    
    context.response = requests.post(f"{BASE_URL}/todos", json=context.sent_payload, headers=headers)

@then("The API response status code should be {status_code:d}")
def step_impl(context, status_code):
    assert context.response.status_code == status_code, \
        f"Expected status {status_code}, but received {context.response.status_code}"

@then("The response body should contain the created item text")
def step_impl(context):
    # 1. Parse JSON response
    response_data = context.response.json()
    
    # 2. Schema Validation (Verify keys exist and have correct data types)
    assert "id" in response_data, "Schema Error: 'id' key missing in response"
    assert "title" in response_data, "Schema Error: 'title' key missing in response"
    assert "doneStatus" in response_data, "Schema Error: 'doneStatus' key missing in response"
    assert "description" in response_data, "Schema Error: 'description' key missing in response"
    
    # Python 3.14+ handles boolean evaluation cleanly; strings come back as 'true'/'false' from this API
    assert isinstance(response_data["id"], (int, str)), f"Data Type Error: 'id' should be a string or integer, got {type(response_data['id'])}"
    
    # 3. Data Integrity Validation (Compare what we sent vs what the server saved)
    assert response_data["title"] == context.sent_payload["title"], \
        f"Data Mismatch: Sent title '{context.sent_payload['title']}', but server returned '{response_data['title']}'"
        
    assert response_data["description"] == context.sent_payload["description"], \
        f"Data Mismatch: Sent description '{context.sent_payload['description']}', but server returned '{response_data['description']}'"
    
    # Convert string response to Python boolean if API normalizes to strings
    server_status = str(response_data["doneStatus"]).lower() == "true"
    assert server_status == context.sent_payload["doneStatus"], \
        f"Data Mismatch: Expected doneStatus to be {context.sent_payload['doneStatus']}, got {response_data['doneStatus']}"
        
    print(f"✓ API Entity Verified! ID: {response_data['id']} matches our schema completely.")