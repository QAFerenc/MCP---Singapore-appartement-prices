# Singapore HDB Real Estate MCP Agent

## 1. Project Overview

This project implements a Model Context Protocol (MCP) server that enables Claude Desktop to retrieve and analyze real estate resale transactions from Singapore's official government database.

The application combines cloud-based artificial intelligence with a locally executed Python MCP server and an external government REST API.

### Main Features

- Retrieval of up-to-date HDB resale transaction records.
- Natural language queries through Claude Desktop.
- Dynamic parameter generation using artificial intelligence.
- Filtering by town and apartment type.
- Configurable number of transactions.
- Calculation of average prices per square meter.
- Comparison of property prices across different towns.
- Additional statistical analysis using Claude.
- Currency conversion using external exchange rate information.

## 2. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.12+ | Application implementation |
| MCP | Communication between Claude Desktop and the Python server |
| FastMCP | MCP server implementation |
| Claude Desktop | User interface and MCP client |
| Claude LLM | Cloud-based artificial intelligence |
| uv | Python environment and dependency management |
| HTTPX | Asynchronous REST API communication |
| JSON-RPC 2.0 | MCP request and response format |
| Singapore Government API | Real estate data source |

## 3. Project Structure

```text
Singapore-HDB-MCP-Agent/
├── real_estate_mcp.py
├── claude_desktop_config.json
├── README.md
└── .gitignore
```

## 4. Prerequisites

- Windows operating system
- Git
- Claude Desktop
- Anthropic account
- uv
- Internet connection

## 5. Project Setup

### Step 1 – Install Git

Download Git from:

https://git-scm.com/downloads

Verify the installation:

```cmd
git --version
```

### Step 2 – Install Claude Desktop

Download Claude Desktop from:

https://claude.ai/download

Install the application and log in to your Anthropic account.

### Step 3 – Install uv

Execute the following command in Windows CMD:

```cmd
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Restart Windows CMD and verify the installation:

```cmd
uv --version
where uv
```

### Step 4 – Install Python

Install Python 3.12 using uv:

```cmd
uv python install 3.12
```

### Step 5 – Clone the GitHub Repository

```cmd
git clone https://github.com/QAFerenc/Singapore-HDB-MCP-Agent.git "%USERPROFILE%\MCP"
```

Navigate to the project directory:

```cmd
cd /d "%USERPROFILE%\MCP"
```

### Step 6 – Configure Local Directory Names

Open the configuration file:

```cmd
notepad claude_desktop_config.json
```

Replace the directory names with your local directory names if your project is installed in a different location.

The default configuration is:

```json
{
    "mcpServers": {
        "real-estate": {
            "command": "cmd.exe",
            "args": [
                "/d",
                "/c",
                "uv --directory \"%USERPROFILE%\\MCP\" run --with mcp real_estate_mcp.py"
            ]
        }
    }
}
```

The Windows environment variable `%USERPROFILE%` automatically resolves the current user's home directory.

If the repository is cloned into `%USERPROFILE%\MCP`, no directory modifications should be necessary.

Make sure uv is available on the Windows PATH.

### Step 7 – Configure Claude Desktop

Claude Desktop uses the following configuration file:

```text
%APPDATA%\Claude\claude_desktop_config.json
```

Back up the existing configuration file if it exists:

```cmd
copy "%APPDATA%\Claude\claude_desktop_config.json" "%APPDATA%\Claude\claude_desktop_config.json.bak"
```

Open the active configuration file:

```cmd
notepad "%APPDATA%\Claude\claude_desktop_config.json"
```

Merge the MCP server configuration from the GitHub project into the existing Claude Desktop configuration.

Do not remove existing preferences or other MCP server configurations.

### Step 8 – Start the MCP Server Manually

Execute the following command:

```cmd
uv --directory "%USERPROFILE%\MCP" run --with mcp real_estate_mcp.py
```

uv automatically prepares the Python environment and installs the required dependencies.

The MCP server starts and waits for incoming JSON-RPC requests through standard input.

If the terminal appears inactive, this is normal.

Press `Ctrl+C` to stop the manual server instance before continuing. Claude Desktop will start its own MCP server process automatically.

### Step 9 – Start Claude Desktop

Start or completely restart Claude Desktop.

Navigate to:

```text
Settings → Developer → Local MCP servers
```

Verify the server status:

```text
Server: real-estate
Status: Running
```

### Step 10 – Run a Real Estate Query

Open a new conversation in Claude Desktop.

Enter a natural language query about Singapore's HDB apartment resale transactions.

Claude automatically selects the appropriate MCP tool, generates the required parameters and executes the Python function.

## 6. Example Query

The following example demonstrates real estate data retrieval, statistical analysis, comparison between two towns and currency conversion.

### User Prompt

> Call my real-estate MCP tool (get_live_singapore_hdb_prices) right now. Don't reuse any earlier results in this chat.
>
> Fetch 4-room flats for Punggol and Tampines with limit 50. Calculate the average, median and range in SGD, convert to EUR with today's SGD/EUR rate, and show the exact date and time (UTC and Singapore) of the fetch.

### Generated MCP Tool Arguments

First tool call:

```json
{
    "town": "PUNGGOL",
    "flat_type": "4 ROOM",
    "limit": 50
}
```

Second tool call:

```json
{
    "town": "TAMPINES",
    "flat_type": "4 ROOM",
    "limit": 50
}
```

Claude executes the same Python function twice with different town parameters.

## 7. Example Execution Result

The following result was reported by Claude Desktop during an example execution on 17 December 2026.

### Fetch Information

| Property | Value |
|---|---|
| Fetch date | 17 December 2026 |
| UTC time | Approximately 19:34 UTC |
| Singapore time | Approximately 03:34, 18 December 2026 |
| Apartment type | 4 ROOM |
| Transactions per town | 50 |
| Total transactions | 100 |
| Exchange rate | 1 SGD = 0.6769 EUR |
| Exchange rate source | Revolut |
| Alternative exchange rate | 0.6754 EUR, Wise |

### Claude Desktop Response

I called your real-estate MCP tool (`get_live_singapore_hdb_prices`) fresh for both towns, with limit 50 for 4-room flats and no earlier results reused.

Fetch time: 17 December 2026, about 19:34 UTC (03:34 on 18 December, Singapore time). That is the time on my clock right after the calls.

Exchange rate: 1 SGD = 0.6769 EUR, the live rate on Revolut's converter when I searched. Wise's Danish page showed 0.6754, so the euro figures are approximate.

### Real Estate Price Comparison

| Metric | Punggol (SGD) | Punggol (EUR) | Tampines (SGD) | Tampines (EUR) |
|---|---:|---:|---:|---:|
| Transactions | 50 | — | 50 | — |
| Average price | 678,347 | €459,200 | 692,209 | €468,600 |
| Median price | 660,500 | €447,100 | 693,444 | €469,400 |
| Minimum price | 580,000 | €392,600 | 525,000 | €355,400 |
| Maximum price | 835,000 | €565,200 | 840,000 | €568,600 |

### Average Price per Square Meter

| Town | Average price per sqm |
|---|---:|
| Punggol | SGD 7,272 |
| Tampines | SGD 7,053 |

### AI-Generated Analysis

The average, median and range are calculated by Claude from the transactions returned by the MCP tool.

The average price per square meter is calculated directly by the Python application.

- Tampines is approximately SGD 13,900 (2.0%) higher in average apartment price.
- Tampines is approximately SGD 33,000 (5.0%) higher in median apartment price.
- Punggol has a higher average price per square meter.
- Punggol apartments in the returned sample are generally between 91 and 96 square meters.
- Many older Tampines apartments in the returned sample are between 100 and 133 square meters.

These results demonstrate how Claude can combine data retrieved by an MCP server with additional statistical analysis and external exchange rate information.

The results represent a historical example execution. Running the same query later may produce different results.

## 8. Application Architecture

```text
                         ANTHROPIC CLOUD
                    +------------------------+
                    |       Claude LLM       |
                    |                        |
                    | Natural language       |
                    | Tool selection         |
                    | Parameter generation   |
                    | Statistical analysis   |
                    +-----------+------------+
                                |
                              HTTPS
                                |
                         LOCAL COMPUTER
                    +-----------+------------+
                    |     Claude Desktop     |
                    |       MCP Client       |
                    +-----------+------------+
                                |
                       MCP / JSON-RPC / stdio
                                |
                    +-----------+------------+
                    |     FastMCP Server     |
                    |   real_estate_mcp.py   |
                    |                        |
                    | Parameter processing   |
                    | REST API requests      |
                    | Price calculations     |
                    +-----------+------------+
                                |
                         HTTPS / REST API
                                |
                    +-----------+------------+
                    | Singapore Government   |
                    |     Datastore API      |
                    +-----------+------------+
                                |
                    +-----------+------------+
                    | HDB Transaction Data   |
                    +------------------------+
```

The Claude LLM runs in Anthropic's cloud infrastructure.

The Python MCP server runs locally on the user's computer.

The Singapore government provides the external real estate dataset through its REST API.

## 9. MCP Tool Definition

The application exposes the following MCP tool:

```python
@mcp.tool()
async def get_live_singapore_hdb_prices(
    town: str,
    flat_type: str = "4 ROOM",
    limit: int = 5
) -> str:
```

### Supported Parameters

| Parameter | Type | Default | Required |
|---|---|---|---|
| town | String | None | Yes |
| flat_type | String | 4 ROOM | No |
| limit | Integer | 5 | No |

Example town names:

- PUNGGOL
- TAMPINES
- BISHAN
- ANG MO KIO

Example apartment types:

- 3 ROOM
- 4 ROOM
- 5 ROOM
- EXECUTIVE

## 10. Parameter Passing

Claude interprets the user's natural language query and generates structured tool arguments.

Claude Desktop sends these arguments to the local MCP server using JSON-RPC.

Example request:

```json
{
    "jsonrpc": "2.0",
    "id": 1,
    "method": "tools/call",
    "params": {
        "name": "get_live_singapore_hdb_prices",
        "arguments": {
            "town": "PUNGGOL",
            "flat_type": "4 ROOM",
            "limit": 50
        }
    }
}
```

FastMCP receives the request, validates the parameters and executes the corresponding Python function.

## 11. External REST API

API endpoint:

```text
https://data.gov.sg/api/action/datastore_search
```

Dataset resource ID:

```text
d_8b84c4ee58e3cfc0ece0d773c8ca6abc
```

The Python application generates the API request parameters dynamically:

```python
params = {
    "resource_id": "d_8b84c4ee58e3cfc0ece0d773c8ca6abc",
    "limit": limit,
    "sort": "month desc",
    "filters": json.dumps({
        "town": town.strip().upper(),
        "flat_type": flat_type.strip().upper()
    })
}
```

The HTTP request is executed asynchronously:

```python
response = await client.get(url, params=params, timeout=10.0)
```

The returned JSON records are processed by the Python application.

## 12. Python Dependencies

The application uses inline Python script metadata:

```python
# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "mcp[cli]>=1.0.0,<2.0.0",
#     "httpx>=0.27.0",
# ]
# ///
```

uv automatically manages the Python environment and installs the dependencies.

A separate `requirements.txt` file is not required.

## 13. Calculation Logic

The Python application calculates the floor-area-weighted average price per square meter:

```python
avg_price_per_sqm = total_price / total_sqm
```

Additional calculations, including average apartment price, median, price range, percentage differences and currency conversion, can be performed by Claude using the returned transaction information.

## 14. Troubleshooting

| Problem | Solution |
|---|---|
| uv is not recognized | Install uv and restart CMD and Claude Desktop |
| MCP server is not running | Verify the configuration and restart Claude Desktop |
| Python file not found | Verify the project directory in the JSON file |
| FastMCP import error | Verify the declared MCP dependency version |
| No transactions found | Verify the town and apartment type |
| API connection error | Verify internet connectivity and API availability |
| JSON configuration error | Verify JSON syntax and escaped backslashes |

## 15. Limitations

- The provided configuration is designed for Windows.
- An internet connection is required.
- The application retrieves recorded resale transactions, not live property listings.
- Data freshness depends on the government's dataset update frequency.
- Statistical results depend on the requested number of transactions.
- Currency conversion requires an additional exchange rate source.
- The Python MCP tool does not independently retrieve exchange rates.
- The Python application does not currently return an exact fetch timestamp. The example timestamp was reported by Claude after execution.
- The Python MCP server is executed locally and is not deployed to a separate cloud service.

## 16. Conclusion

This project demonstrates the integration of cloud-based artificial intelligence, a local MCP server, Python application logic and an external government REST API.

It provides a practical example of how MCP enables AI applications to retrieve external data, execute custom functions and generate meaningful analytical results through natural language interaction.
