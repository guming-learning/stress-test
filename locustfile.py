from locust import HttpUser, task, events
from azure.identity import AzureCliCredential
import random

# Shared token for all users
_shared_token = None

@events.test_start.add_listener
def on_test_start(environment, **kwargs):
    """Get Azure bearer token once at test start"""
    global _shared_token
    credential = AzureCliCredential()
    token = credential.get_token("https://ai.azure.com/.default")
    _shared_token = token.token
    print("Token acquired and will be shared by all users")

class AzureAIUser1(HttpUser):
    host = "https://migu-hosted-agent-stress-test-00.services.ai.azure.com/"
    
    @task
    def call_agent(self):
        headers = {
            "Authorization": f"Bearer {_shared_token}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "stream": False,
            "agent": {
                "type": "agent_reference",
                "name": "echo-agent"
            },
            "input": "Who's the most beautifuly woman in the world?"
        }
        
        response = self.client.post(
            "/api/projects/proj-default/openai/responses?api-version=2025-05-15-preview",
            json=payload,
            headers=headers
        )
        
        """
        # Debug: Print all error responses
        if response.status_code >= 400:
            print(f"ERROR - Status: {response.status_code}")
            print(f"Request URL: {response.url}")
            print(f"Response: {response.text}")
            print(f"Headers: {response.headers}")
            print("-" * 80)
        
        # Print only 1% of successful responses
        elif random.random() < 0.01:
            print(f"Status: {response.status_code}")
            print(f"Response: {response.text}")
            print("-" * 80)
        """
