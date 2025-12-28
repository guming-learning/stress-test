# Hosted Agent Stress Test

This project contains stress testing tools for Azure AI Agent Service using Locust.

## Prerequisites

- Python 3.7+
- Azure CLI installed and authenticated (`az login`)

## Installation

1. Clone or download this repository
2. Create a Python virtual environment:
   ```bash
   python -m venv .venv
   ```
3. Activate the virtual environment:
   - Windows PowerShell: `.\.venv\Scripts\Activate.ps1`
   - Windows CMD: `.\.venv\Scripts\activate.bat`
   - Linux/Mac: `source .venv/bin/activate`
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Login to Azure:
   ```bash
   az login
   ```

## Single Machine Stress Test

To run a stress test on a single machine:

1. Make sure you're in the project directory and the virtual environment is activated
2. Start Locust with the web UI:
   ```bash
   locust
   ```
3. Open your browser and navigate to http://localhost:8089
4. Configure the test parameters:
   - **Number of users**: Total number of users to simulate (e.g., 80 for AgentUser10-AgentUser89)
   - **Spawn rate**: How many users to start per second (e.g., 10)
   - **Host**: Leave empty (hosts are defined in the locustfile)
5. Click **Start swarming** to begin the test

### Headless Mode (No Web UI)

To run without the web UI:
```bash
locust --headless --users 80 --spawn-rate 10
```

Press `Ctrl+C` to stop the test and see the final statistics.

## Multi-Machine Stress Test (Master-Worker Setup)

For larger scale tests, you can distribute the load across multiple machines using Locust's master-worker mode.

### Architecture

- **Master machine**: Controls the test, provides the web UI, and aggregates results
- **Worker machines**: Generate the actual load by running user simulations

### Setup Instructions

#### 1. Master Machine Setup

1. Complete the installation steps above
2. Find your master machine's IP address:
   - Windows: `ipconfig`
   - Linux/Mac: `ifconfig` or `ip addr`
3. Start Locust in master mode:
   ```bash
   locust --master
   ```
4. The web UI will be available at http://localhost:8089
5. Note: The master will wait for workers to connect before you can start the test

#### 2. Worker Machine Setup (Windows PowerShell)

On each worker machine, use the provided `setup-workers.ps1` script for automated setup:

1. **Edit the script** to update the master host IP:
   - Open `setup-workers.ps1`
   - Change the `--master-host` parameter to your master machine's IP address:
     ```powershell
     locust -f - --worker --master-host <MASTER_IP_ADDRESS>
     ```
     Example: `locust -f - --worker --master-host 10.0.1.249`

2. **Run the script**:
   ```powershell
   .\setup-workers.ps1
   ```

The script will automatically:
- Login to Azure
- Create the project directory on Q: drive
- Set up a Python virtual environment
- Install required packages
- Start the Locust worker with auto-restart capability
- Automatically reconnect if the connection drops

#### 3. Worker Machine Setup (Manual)

If you prefer manual setup or are on Linux/Mac:

1. Complete the installation steps above
2. Copy the `locustfile.py` to the worker machine
3. Start the worker with the master's IP address:
   ```bash
   locust --worker --master-host <MASTER_IP_ADDRESS>
   ```
   Example: `locust --worker --master-host 10.0.1.249`

#### 4. Running the Distributed Test

1. Verify that all workers are connected (check the master's web UI or console output)
2. In the master's web UI (http://localhost:8089), configure the test parameters
3. Click **Start swarming** to begin the distributed test
4. The load will be automatically distributed across all connected workers
5. Results are aggregated and displayed on the master's web UI

### Notes

- Each worker can handle approximately 1000-2000 concurrent users depending on hardware
- Workers can be added or removed during a test
- Network latency between master and workers should be minimal for best results
- The master machine requires minimal resources as it only coordinates; workers do the heavy lifting

## Test Configuration

### User Classes

The `locustfile.py` contains 80 user classes (AgentUser10-AgentUser89), each targeting a different Azure AI service endpoint:
- AgentUser10 → `https://migu-stress-test-10.services.ai.azure.com`
- AgentUser11 → `https://migu-stress-test-11.services.ai.azure.com`
- ... and so on ...
- AgentUser89 → `https://migu-stress-test-89.services.ai.azure.com`

### Token Management

- Azure bearer tokens are acquired once at test start and shared across all users
- Tokens automatically refresh every 10 minutes to prevent expiration
- Token refresh is thread-safe using locks

### Sampling and Logging

- Non-successful requests (status code >= 400) are logged with full details
- 0.01% of successful requests are randomly sampled and logged
- Each log includes:
  - Request URL
  - Elapsed time
  - Request body
  - Response headers
  - Response body (compact JSON format)

## Monitoring

Locust provides real-time metrics including:
- **RPS (Requests Per Second)**: Total aggregate across all users
- **Response times**: Min, max, average, and percentiles
- **Failure rate**: Percentage of failed requests
- **Active users**: Number of currently active simulated users

## Stopping the Test

- **Single machine**: Press `Ctrl+C` in the terminal or click **Stop** in the web UI
- **Master-worker**: Stop the master (workers will automatically disconnect)
- **Workers**: Press `Ctrl+C` in the terminal (they will reconnect if using `setup-workers.ps1`)

## Troubleshooting

### "Token acquisition failed"
- Run `az login` to authenticate with Azure
- Verify you have access to the Azure AI service

### "Workers not connecting"
- Check firewall settings (Locust uses ports 5557 and 5558 for master-worker communication)
- Verify the master host IP address is correct
- Ensure network connectivity between master and workers

### "Too many open connections"
- Reduce the number of users or spawn rate
- Add more worker machines to distribute the load

### High response times
- Check network bandwidth
- Verify the target service can handle the load
- Consider reducing concurrent users
