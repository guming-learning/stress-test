from locust import HttpUser, task, events
from azure.identity import AzureCliCredential
import random
import time
import threading
import json

# Shared token for all users
_shared_token = None
_token_timestamp = None
_token_lock = threading.Lock()

@events.test_start.add_listener
def on_test_start(environment, **kwargs):
    """Get Azure bearer token once at test start"""
    global _shared_token, _token_timestamp
    credential = AzureCliCredential()
    token = credential.get_token("https://ai.azure.com/.default")
    _shared_token = token.token
    _token_timestamp = time.time()
    print("Token acquired and will be shared by all users")

def refresh_token_if_needed():
    """Refresh token if it's older than 10 minutes"""
    global _shared_token, _token_timestamp
    
    current_time = time.time()
    if _token_timestamp is None or (current_time - _token_timestamp) > 600:  # 600 seconds = 10 minutes
        with _token_lock:
            credential = AzureCliCredential()
            token = credential.get_token("https://ai.azure.com/.default")
            _shared_token = token.token
            _token_timestamp = time.time()
            print(f"Token refreshed at {time.strftime('%Y-%m-%d %H:%M:%S')}")

# Base class with common task logic
class BaseAgentUser(HttpUser):
    host = None
    abstract = True
    agent_name = None  # Will be overridden in subclasses
    
    @task
    def call_agent(self):
        refresh_token_if_needed()
        
        headers = {
            "Authorization": f"Bearer {_shared_token}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "stream": False,
            "agent": {
                "type": "agent_reference",
                "name": self.agent_name
            },
            "input": "Who's the most beautifuly woman in the world?"
        }
        
        start_time = time.time()
        response = self.client.post(
            "/api/projects/proj-default/openai/responses?api-version=2025-05-15-preview",
            json=payload,
            headers=headers
        )
        elapsed_time = time.time() - start_time
        
        if response.status_code >= 400 or random.random() < 0.0001:
            print(f"Request URL: {response.url}")
            print(f"Elapsed time: {elapsed_time:.3f}s")
            # print(f"Request Headers: {response.request.headers}")
            print(f"Request Body: {response.request.body}")
            print(f"Response Headers: {response.headers}")
            try:
                response_json = response.json()
                print(f"Response: {json.dumps(response_json, separators=(',', ':'))}")
            except:
                print(f"Response: {response.text}")
            print("-" * 80)


class AgentUser10(BaseAgentUser):
    host = "https://migu-stress-test-10.services.ai.azure.com"
    agent_name = "echo-agent-000"

"""
class AgentUser11(BaseAgentUser):
    host = "https://migu-stress-test-11.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser12(BaseAgentUser):
    host = "https://migu-stress-test-12.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser13(BaseAgentUser):
    host = "https://migu-stress-test-13.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser14(BaseAgentUser):
    host = "https://migu-stress-test-14.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser15(BaseAgentUser):
    host = "https://migu-stress-test-15.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser16(BaseAgentUser):
    host = "https://migu-stress-test-16.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser17(BaseAgentUser):
    host = "https://migu-stress-test-17.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser18(BaseAgentUser):
    host = "https://migu-stress-test-18.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser19(BaseAgentUser):
    host = "https://migu-stress-test-19.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser20(BaseAgentUser):
    host = "https://migu-stress-test-20.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser21(BaseAgentUser):
    host = "https://migu-stress-test-21.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser22(BaseAgentUser):
    host = "https://migu-stress-test-22.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser23(BaseAgentUser):
    host = "https://migu-stress-test-23.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser24(BaseAgentUser):
    host = "https://migu-stress-test-24.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser25(BaseAgentUser):
    host = "https://migu-stress-test-25.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser26(BaseAgentUser):
    host = "https://migu-stress-test-26.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser27(BaseAgentUser):
    host = "https://migu-stress-test-27.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser28(BaseAgentUser):
    host = "https://migu-stress-test-28.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser29(BaseAgentUser):
    host = "https://migu-stress-test-29.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser30(BaseAgentUser):
    host = "https://migu-stress-test-30.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser31(BaseAgentUser):
    host = "https://migu-stress-test-31.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser32(BaseAgentUser):
    host = "https://migu-stress-test-32.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser33(BaseAgentUser):
    host = "https://migu-stress-test-33.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser34(BaseAgentUser):
    host = "https://migu-stress-test-34.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser35(BaseAgentUser):
    host = "https://migu-stress-test-35.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser36(BaseAgentUser):
    host = "https://migu-stress-test-36.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser37(BaseAgentUser):
    host = "https://migu-stress-test-37.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser38(BaseAgentUser):
    host = "https://migu-stress-test-38.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser39(BaseAgentUser):
    host = "https://migu-stress-test-39.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser40(BaseAgentUser):
    host = "https://migu-stress-test-40.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser41(BaseAgentUser):
    host = "https://migu-stress-test-41.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser42(BaseAgentUser):
    host = "https://migu-stress-test-42.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser43(BaseAgentUser):
    host = "https://migu-stress-test-43.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser44(BaseAgentUser):
    host = "https://migu-stress-test-44.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser45(BaseAgentUser):
    host = "https://migu-stress-test-45.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser46(BaseAgentUser):
    host = "https://migu-stress-test-46.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser47(BaseAgentUser):
    host = "https://migu-stress-test-47.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser48(BaseAgentUser):
    host = "https://migu-stress-test-48.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser49(BaseAgentUser):
    host = "https://migu-stress-test-49.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser50(BaseAgentUser):
    host = "https://migu-stress-test-50.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser51(BaseAgentUser):
    host = "https://migu-stress-test-51.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser52(BaseAgentUser):
    host = "https://migu-stress-test-52.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser53(BaseAgentUser):
    host = "https://migu-stress-test-53.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser54(BaseAgentUser):
    host = "https://migu-stress-test-54.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser55(BaseAgentUser):
    host = "https://migu-stress-test-55.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser56(BaseAgentUser):
    host = "https://migu-stress-test-56.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser57(BaseAgentUser):
    host = "https://migu-stress-test-57.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser58(BaseAgentUser):
    host = "https://migu-stress-test-58.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser59(BaseAgentUser):
    host = "https://migu-stress-test-59.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser60(BaseAgentUser):
    host = "https://migu-stress-test-60.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser61(BaseAgentUser):
    host = "https://migu-stress-test-61.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser62(BaseAgentUser):
    host = "https://migu-stress-test-62.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser63(BaseAgentUser):
    host = "https://migu-stress-test-63.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser64(BaseAgentUser):
    host = "https://migu-stress-test-64.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser65(BaseAgentUser):
    host = "https://migu-stress-test-65.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser66(BaseAgentUser):
    host = "https://migu-stress-test-66.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser67(BaseAgentUser):
    host = "https://migu-stress-test-67.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser68(BaseAgentUser):
    host = "https://migu-stress-test-68.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser69(BaseAgentUser):
    host = "https://migu-stress-test-69.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser70(BaseAgentUser):
    host = "https://migu-stress-test-70.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser71(BaseAgentUser):
    host = "https://migu-stress-test-71.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser72(BaseAgentUser):
    host = "https://migu-stress-test-72.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser73(BaseAgentUser):
    host = "https://migu-stress-test-73.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser74(BaseAgentUser):
    host = "https://migu-stress-test-74.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser75(BaseAgentUser):
    host = "https://migu-stress-test-75.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser76(BaseAgentUser):
    host = "https://migu-stress-test-76.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser77(BaseAgentUser):
    host = "https://migu-stress-test-77.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser78(BaseAgentUser):
    host = "https://migu-stress-test-78.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser79(BaseAgentUser):
    host = "https://migu-stress-test-79.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser80(BaseAgentUser):
    host = "https://migu-stress-test-80.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser81(BaseAgentUser):
    host = "https://migu-stress-test-81.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser82(BaseAgentUser):
    host = "https://migu-stress-test-82.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser83(BaseAgentUser):
    host = "https://migu-stress-test-83.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser84(BaseAgentUser):
    host = "https://migu-stress-test-84.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser85(BaseAgentUser):
    host = "https://migu-stress-test-85.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser86(BaseAgentUser):
    host = "https://migu-stress-test-86.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser87(BaseAgentUser):
    host = "https://migu-stress-test-87.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser88(BaseAgentUser):
    host = "https://migu-stress-test-88.services.ai.azure.com"
    agent_name = "echo-agent-000"

class AgentUser89(BaseAgentUser):
    host = "https://migu-stress-test-89.services.ai.azure.com"
    agent_name = "echo-agent-000"
    """