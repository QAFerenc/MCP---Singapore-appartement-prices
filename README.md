# Singapore HDB Real Estate MCP Agent

## 1. Project Overview

This project implements a Model Context Protocol (MCP) server that enables Claude Desktop to retrieve and analyze real estate resale transactions from Singapore's official government database.

The application combines cloud-based artificial intelligence with a locally executed Python MCP server and an external government REST API.

### Main Features

- Retrieval of the latest available HDB resale transaction records.
- Natural language queries through Claude Desktop.
- Automatic MCP tool discovery.
- Dynamic parameter generation using artificial intelligence.
- Filtering by town and apartment type.
- Configurable number of transactions.
- Calculation of average prices per square meter.
- Comparison of property prices across different towns.
- Multiple MCP tool call orchestration.
- Additional statistical analysis using Claude.
- Currency conversion using external exchange rate information.
- Automatic Python dependency management using uv.

## 2. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.12+ | Application implementation |
| MCP | Communication between Claude Desktop and the Python server |
| FastMCP | MCP server implementation |
| Claude Desktop | User interface and MCP host |
| Claude LLM | Cloud-based artificial intelligence |
| uv | Python environment and dependency management |
| HTTPX | Asynchronous REST API communication |
| JSON-RPC 2.0 | MCP request and response format |
| stdio | Local interprocess communication |
| JSON Schema | Tool parameter definitions |
| Singapore Government API | Real estate data source |
| Git and GitHub | Source code management |
| Mermaid | Technical architecture and sequence diagrams |

## 3. Project Structure

```text
Singapore-HDB-MCP-Agent/
├── real_estate_mcp.py
├── claude_desktop_config.json
├── README.md
└── .gitignore
```

### File Descriptions

| File | Description |
|---|---|
| real_estate_mcp.py | Python MCP server implementation |
| claude_desktop_config.json | Generic Claude Desktop MCP configuration |
| README.md | Project documentation and setup instructions |
| .gitignore | Defines files excluded from version control |

## 4. Prerequisites

- Windows operating system
- Git
- Claude Desktop
- Anthropic account
- uv
- Python 3.12 or higher
- Internet connection

No separate cloud hosting account, database installation or local HTTP server is required.

## 5. Project Setup

### Step 1 – Install Git

Download and install Git from:

https://git-scm.com/downloads

Verify the installation in Windows CMD:

```cmd
git --version
```

### Step 2 – Install Claude Desktop

Download Claude Desktop from:

https://claude.ai/download

Install the application and log in to your Anthropic account.

### Step 3 – Install uv

uv is a Python package manager, environment manager and application launcher.

Execute the following command in Windows CMD:

```cmd
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Restart Windows CMD after installation.

Verify the installation:

```cmd
uv --version
```

Verify the executable location:

```cmd
where uv
```

Make sure uv is available on the Windows PATH.

### Step 4 – Install Python

Install Python 3.12 using uv:

```cmd
uv python install 3.12
```

Verify the installed Python versions:

```cmd
uv python list --only-installed
```

### Step 5 – Clone the GitHub Repository

Execute the following command in Windows CMD:

```cmd
git clone https://github.com/QAFerenc/Singapore-HDB-MCP-Agent.git "%USERPROFILE%\MCP"
```

Navigate to the project directory:

```cmd
cd /d "%USERPROFILE%\MCP"
```

Display the project files:

```cmd
dir /a
```

The directory should contain:

```text
real_estate_mcp.py
claude_desktop_config.json
README.md
.gitignore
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

The Windows environment variable `%USERPROFILE%` automatically resolves the current user's home directory when expanded by CMD.

To display its value:

```cmd
echo %USERPROFILE%
```

If the repository is cloned into `%USERPROFILE%\MCP`, no directory modifications should be necessary.

If uv is not available on the Windows PATH, configure its absolute executable path.

### Step 7 – Configure Claude Desktop

Claude Desktop uses the following configuration file:

```text
%APPDATA%\Claude\claude_desktop_config.json
```

Display the actual AppData directory:

```cmd
echo %APPDATA%
```

Open the Claude configuration directory:

```cmd
explorer "%APPDATA%\Claude"
```

Back up the existing configuration file, if it exists:

```cmd
copy "%APPDATA%\Claude\claude_desktop_config.json" "%APPDATA%\Claude\claude_desktop_config.json.bak"
```

Open the active configuration file:

```cmd
notepad "%APPDATA%\Claude\claude_desktop_config.json"
```

Merge the MCP server configuration from the GitHub project into the existing Claude Desktop configuration.

Do not remove existing preferences or other MCP server configurations.

The configuration file stored in the GitHub repository is a generic configuration template. Claude Desktop reads the active configuration from its AppData directory.

### Step 8 – Start the MCP Server Manually

Execute the following command:

```cmd
uv --directory "%USERPROFILE%\MCP" run --with mcp real_estate_mcp.py
```

uv automatically prepares the Python environment and installs the required dependencies.

The MCP server starts and waits for incoming JSON-RPC requests through standard input.

If the terminal appears inactive, this is normal. The server is waiting for MCP requests.

Press `Ctrl+C` to stop the manual server instance before continuing.

Claude Desktop will start its own MCP server process automatically.

This manual startup step is useful for verifying that the Python application starts without errors.

### Step 9 – Start Claude Desktop

Start or completely restart Claude Desktop, including closing any existing instance in the Windows system tray.

Navigate to:

```text
Settings → Developer → Local MCP servers
```

Verify the server status:

```text
Server: real-estate
Status: Running
```

Claude Desktop automatically starts the Python application using the active JSON configuration.

### Step 10 – Run a Real Estate Query

Open a new conversation in Claude Desktop.

Enter a natural language query about Singapore's HDB apartment resale transactions.

Claude can select the appropriate MCP tool, generate the required parameters and execute the Python function.

## 6. Example Queries

The following five examples demonstrate different capabilities of the Singapore HDB Real Estate MCP Agent, from basic tool discovery to advanced real estate analysis and currency conversion.

The corresponding reported execution results are presented in Section 7.

### Example 1 – MCP Tool Discovery

**User prompt:**

> List all available tools from my real-estate MCP server and explain their parameters.

**Expected tool:**

```text
get_live_singapore_hdb_prices
```

**Expected parameters:**

| Parameter | Type | Default | Required |
|---|---|---|---|
| town | String | None | Yes |
| flat_type | String | 4 ROOM | No |
| limit | Integer | 5 | No |

This example verifies that Claude Desktop can discover the registered MCP tool and recognize its parameters.

### Example 2 – Basic Real Estate Data Retrieval

**User prompt:**

> Show me the latest 10 four-room HDB resale transactions in Tampines, Singapore, using my real-estate MCP tool. Do not use web search.

**Expected MCP tool arguments:**

```json
{
    "town": "TAMPINES",
    "flat_type": "4 ROOM",
    "limit": 10
}
```

**Expected functionality:**

- Retrieve up to 10 recent resale transactions.
- Display apartment prices and floor areas.
- Display transaction months and addresses.
- Calculate the average price per square meter.

### Example 3 – Default Parameter Handling

**User prompt:**

> Call my real-estate MCP tool with Punggol as the town. Use the default values for the other parameters.

**Expected MCP tool arguments:**

```json
{
    "town": "PUNGGOL"
}
```

The Python function applies the following default values:

```python
town = "PUNGGOL"
flat_type = "4 ROOM"
limit = 5
```

This demonstrates how FastMCP and Python handle optional function parameters.

Claude may alternatively include the default values explicitly in its tool call.

### Example 4 – Property Price Comparison Between Two Towns

**User prompt:**

> Compare the average price per square meter of four-room HDB apartments in Punggol and Tampines, Singapore.
>
> Use the latest 50 transactions from each town.
>
> Use my real-estate MCP tool instead of web search.

**Expected first MCP tool call:**

```json
{
    "town": "PUNGGOL",
    "flat_type": "4 ROOM",
    "limit": 50
}
```

**Expected second MCP tool call:**

```json
{
    "town": "TAMPINES",
    "flat_type": "4 ROOM",
    "limit": 50
}
```

**Expected functionality:**

- Execute the MCP tool separately for both towns.
- Retrieve up to 100 transactions in total.
- Compare average prices per square meter.
- Calculate absolute and percentage price differences.
- Explain the differences between the two property markets.

### Example 5 – Advanced Real Estate Analysis and Currency Conversion

**User prompt:**

> Call my real-estate MCP tool (get_live_singapore_hdb_prices) right now. Don't reuse any earlier results in this chat.
>
> Fetch 4-room flats for Punggol and Tampines with limit 50. Calculate the average, median and range in SGD, convert to EUR with today's SGD/EUR rate, and show the exact date and time (UTC and Singapore) of the fetch.

**Expected first MCP tool call:**

```json
{
    "town": "PUNGGOL",
    "flat_type": "4 ROOM",
    "limit": 50
}
```

**Expected second MCP tool call:**

```json
{
    "town": "TAMPINES",
    "flat_type": "4 ROOM",
    "limit": 50
}
```

**Expected functionality:**

- Execute fresh MCP tool calls without reusing earlier results.
- Retrieve the latest available recorded transactions.
- Calculate average apartment prices.
- Calculate median apartment prices.
- Determine minimum and maximum apartment prices.
- Calculate average prices per square meter.
- Retrieve a current SGD/EUR exchange rate from an external source.
- Convert Singapore Dollar prices into Euros.
- Report the approximate execution time in UTC and Singapore time.
- Generate a comparative real estate market analysis.

The exact API fetch timestamp is not currently returned by the Python MCP server. Claude can report an approximate execution time if reliable time information is available.

Exchange rate retrieval requires access to an additional external information source.

## 7. Example Execution Results

The following examples demonstrate the execution of the Singapore HDB Real Estate MCP Agent through Claude Desktop.

All five examples are based on reported results from 17 December 2026.

Examples 1–4 were performed without web search. Example 5 additionally used external exchange rate information.

The real estate transaction data was retrieved from Singapore's official Government Datastore API, according to the reported MCP tool output.

The results are historical and have not been independently validated against the original government transaction records.

---

### 7.1. Example 1 – MCP Tool Discovery

#### User Query

> List all available tools from my real-estate MCP server and explain their parameters.

#### Execution Information

| Property | Value |
|---|---|
| Execution date | 17 December 2026 |
| MCP server | real-estate |
| Operation | Tool discovery |
| Web search | No |
| Identified tools | 1 |

#### Claude Desktop Response

The server exposes one tool, `get_live_singapore_hdb_prices`.

Its description says it queries actual resale transactions from Singapore's official government database and calculates the average price per square meter in SGD.

#### Discovered Tool Parameters

| Parameter | Type | Default | Required | Meaning |
|---|---|---|---|---|
| town | String | None | Yes | Town to search, e.g. PUNGGOL, TAMPINES, BISHAN, ANG MO KIO |
| flat_type | String | 4 ROOM | No | Flat layout, e.g. 3 ROOM, 4 ROOM, 5 ROOM, EXECUTIVE |
| limit | Integer | 5 | No | Number of recent transactions to analyze |

#### Execution Result Analysis

The discovered tool definition matches the expected Python function signature:

```python
@mcp.tool()
async def get_live_singapore_hdb_prices(
    town: str,
    flat_type: str = "4 ROOM",
    limit: int = 5
) -> str:
```

Claude reported that it obtained the schema from the tool definition already loaded into the conversation, rather than issuing a new `tools/list` request.

Therefore, the result confirms that Claude had access to the expected tool definition, but it does not independently confirm that no other tools were available.

#### Demonstrated Technical Capabilities

- MCP tool registration.
- Automatic tool discovery.
- JSON Schema generation.
- Python type annotation interpretation.
- Required and optional parameter identification.
- Default parameter identification.
- Natural language interpretation of tool documentation.

---

### 7.2. Example 2 – Basic Real Estate Data Retrieval

#### User Query

> Show me the latest 10 four-room HDB resale transactions in Tampines, Singapore, using my real-estate MCP tool. Do not use web search.

#### Execution Information

| Property | Value |
|---|---|
| Execution date | 17 December 2026 |
| MCP server | real-estate |
| Town | TAMPINES |
| Apartment type | 4 ROOM |
| Requested transactions | 10 |
| Returned transactions | 10 |
| MCP tool calls | 1 |
| Data source | Singapore Government Datastore |
| Web search | No |

#### Generated MCP Tool Arguments

```json
{
    "town": "TAMPINES",
    "flat_type": "4 ROOM",
    "limit": 10
}
```

#### Python Function Execution

Conceptually, FastMCP executes the following function:

```python
result = await get_live_singapore_hdb_prices(
    town="TAMPINES",
    flat_type="4 ROOM",
    limit=10
)
```

#### Claude Desktop Response

I called the tool with `{"town": "TAMPINES", "flat_type": "4 ROOM", "limit": 10}`.

It analyzed 10 transactions and reported an **average of S$7,619 per sqm**.

#### Retrieved Real Estate Transactions

| Sold | Address | Floor | Size (sqm) | Price (SGD) | SGD/sqm |
|---|---|---|---:|---:|---:|
| Dec 2026 | Blk 134 Simei St 1 | 07–09 | 84 | 530,000 | 6,310 |
| Dec 2026 | Blk 131 Simei St 1 | 04–06 | 104 | 650,888 | 6,259 |
| Dec 2026 | Blk 151 Simei St 1 | 04–06 | 103 | 650,000 | 6,311 |
| Dec 2026 | Blk 225 Simei St 4 | 10–12 | 104 | 688,000 | 6,615 |
| Dec 2026 | Blk 622B Tampines Ave 12 | 07–09 | 93 | 818,888 | 8,805 |
| Dec 2026 | Blk 622A Tampines Ave 12 | 04–06 | 93 | 748,000 | 8,043 |
| Dec 2026 | Blk 622B Tampines Ave 12 | 07–09 | 93 | 765,000 | 8,226 |
| Dec 2026 | Blk 622A Tampines Ave 12 | 10–12 | 93 | 790,000 | 8,495 |
| Dec 2026 | Blk 622B Tampines Ave 12 | 13–15 | 93 | 820,000 | 8,817 |
| Dec 2026 | Blk 622B Tampines Ave 12 | 13–15 | 93 | 800,000 | 8,602 |

#### Result Summary

| Metric | Value |
|---|---:|
| Analyzed transactions | 10 |
| Reported weighted average price per sqm | SGD 7,619 |
| Minimum apartment price | SGD 530,000 |
| Maximum apartment price | SGD 820,000 |
| Minimum apartment size | 84 sqm |
| Maximum apartment size | 104 sqm |
| Transaction month | December 2026 |

#### Execution Result Analysis

The reported execution demonstrates retrieval of the requested number of transactions for the specified town and apartment type.

The returned records demonstrate that apartment prices vary significantly depending on location, apartment size and other property characteristics.

The weighted average price per square meter is intended to be calculated directly by the Python application.

The reported average should be reconciled with the individual transaction records before treating this example as a verified calculation test.

#### Demonstrated Technical Capabilities

- Natural language parameter generation.
- Single MCP tool execution.
- JSON-RPC parameter passing.
- Python function argument processing.
- Asynchronous REST API communication.
- Government database filtering.
- JSON response processing.
- Numerical data extraction.
- Weighted average price calculation.
- AI-generated tabular presentation.

---

### 7.3. Example 3 – Default Parameter Handling

#### User Query

> Call my real-estate MCP tool with Punggol as the town. Use the default values for the other parameters.

#### Execution Information

| Property | Value |
|---|---|
| Execution date | 17 December 2026 |
| MCP server | real-estate |
| Town | PUNGGOL |
| Apartment type | 4 ROOM (default) |
| Transaction limit | 5 (default) |
| Returned transactions | 5 |
| MCP tool calls | 1 |
| Data source | Singapore Government Datastore |
| Web search | No |

#### Generated MCP Tool Arguments

```json
{
    "town": "PUNGGOL"
}
```

Only the required `town` parameter was explicitly provided.

The Python function automatically applied the default values for the remaining parameters.

#### Effective Python Function Parameters

```python
town = "PUNGGOL"
flat_type = "4 ROOM"
limit = 5
```

#### Python Function Execution

```python
result = await get_live_singapore_hdb_prices(
    town="PUNGGOL"
)
```

This is functionally equivalent to:

```python
result = await get_live_singapore_hdb_prices(
    town="PUNGGOL",
    flat_type="4 ROOM",
    limit=5
)
```

#### Claude Desktop Response

I called the tool with only `{"town": "PUNGGOL"}`.

The server applied its defaults: flat type **4 ROOM** and **5 transactions**.

It reported an **average of S$6,778 per sqm**.

#### Retrieved Real Estate Transactions

| Sold | Address | Floor | Size (sqm) | Price (SGD) | SGD/sqm |
|---|---|---|---:|---:|---:|
| Dec 2026 | Blk 683A Edgedale Plains | 13–15 | 93 | 721,800 | 7,761 |
| Dec 2026 | Blk 121B Edgedale Plains | 04–06 | 93 | 585,000 | 6,290 |
| Dec 2026 | Blk 122A Edgedale Plains | 07–09 | 93 | 600,000 | 6,452 |
| Dec 2026 | Blk 121B Edgedale Plains | 10–12 | 93 | 600,000 | 6,452 |
| Dec 2026 | Blk 662B Edgedale Plains | 04–06 | 92 | 638,000 | 6,935 |

#### Result Summary

| Metric | Value |
|---|---:|
| Analyzed transactions | 5 |
| Reported weighted average price per sqm | SGD 6,778 |
| Minimum apartment price | SGD 585,000 |
| Maximum apartment price | SGD 721,800 |
| Minimum apartment size | 92 sqm |
| Maximum apartment size | 93 sqm |
| Transaction month | December 2026 |

#### Execution Result Analysis

This example demonstrates that the MCP tool can be executed without explicitly specifying every available parameter.

FastMCP and Python handle the omitted optional parameters using the default values declared in the function signature.

The reported execution matches the expected default parameter behavior.

The numerical result should be reconciled with the individual transaction records before marking calculation accuracy as verified.

#### Demonstrated Technical Capabilities

- Required parameter handling.
- Optional parameter handling.
- Default parameter application.
- JSON Schema interpretation.
- Dynamic Python function invocation.
- MCP argument validation.
- REST API request generation.
- Numerical result processing.

---

### 7.4. Example 4 – Property Price Comparison Between Two Towns

#### User Query

> Compare the average price per square meter of four-room HDB apartments in Punggol and Tampines, Singapore.
>
> Use the latest 50 transactions from each town.
>
> Use my real-estate MCP tool instead of web search.

#### Execution Information

| Property | Value |
|---|---|
| Execution date | 17 December 2026 |
| MCP server | real-estate |
| Towns | PUNGGOL, TAMPINES |
| Apartment type | 4 ROOM |
| Transactions per town | 50 |
| Total transactions | 100 |
| MCP tool calls | 2 |
| Transaction period | November–December 2026 |
| Data source | Singapore Government Datastore |
| Web search | No |

#### First MCP Tool Call

```json
{
    "town": "PUNGGOL",
    "flat_type": "4 ROOM",
    "limit": 50
}
```

#### Second MCP Tool Call

```json
{
    "town": "TAMPINES",
    "flat_type": "4 ROOM",
    "limit": 50
}
```

#### Python Function Execution

Conceptually, the following two function executions take place:

```python
punggol_result = await get_live_singapore_hdb_prices(
    town="PUNGGOL",
    flat_type="4 ROOM",
    limit=50
)

tampines_result = await get_live_singapore_hdb_prices(
    town="TAMPINES",
    flat_type="4 ROOM",
    limit=50
)
```

#### Claude Desktop Response

I made two separate calls, one for each town, each with `{"flat_type": "4 ROOM", "limit": 50}`.

Together they returned 100 transactions, mostly from December 2026 plus a few from November.

#### Real Estate Price Comparison

| Metric | Punggol | Tampines |
|---|---:|---:|
| Analyzed transactions | 50 | 50 |
| Average price per sqm | SGD 7,272 | SGD 7,053 |
| Average total apartment price | SGD 678,347 | SGD 692,209 |
| Apartment size range | 91–96 sqm | 84–133 sqm |

#### Average Price per Square Meter

```text
Punggol   | ####################################  7,272 SGD
Tampines  | ###################################   7,053 SGD
```

#### Average Total Apartment Price

```text
Punggol   | ###################################   678,347 SGD
Tampines  | ####################################  692,209 SGD
```

#### Price Difference Analysis

| Metric | Difference | Percentage |
|---|---:|---:|
| Price per sqm: Punggol above Tampines | SGD 219 | 3.1% |
| Price per sqm: Tampines below Punggol | SGD 219 | 3.0% |
| Total price: Tampines above Punggol | SGD 13,862 | 2.0% |

#### AI-Generated Market Analysis

The two price measurements point in opposite directions.

Punggol has a higher average price per square meter, while Tampines has a higher average total apartment price.

**Punggol**

- The returned sample consists predominantly of newer apartments of approximately 93 square meters.
- Locations include Edgedale, Edgefield, Northshore and Sumang.
- Nearly every reported sale is between SGD 6,300 and SGD 9,000 per square meter.
- Some of the highest prices were observed for Northshore apartments on higher floors.

**Tampines**

- The returned sample contains a mixture of older and newer apartments.
- Older, larger apartments in Simei and other Tampines locations range from approximately 100 to 133 square meters.
- Older apartments sell for approximately SGD 5,300–6,600 per square meter.
- Newer apartments of approximately 93 square meters on Tampines Avenue 12 and Street 61 reach approximately SGD 8,000–9,000 per square meter.

Tampines' larger apartments help explain why its average total apartment price is higher despite its lower weighted average price per square meter.

These observations describe the returned sample rather than establishing a definitive explanation for the entire property market.

#### Comparison with Example 2

| Metric | Example 2 | Example 4 |
|---|---:|---:|
| Town | Tampines | Tampines |
| Apartment type | 4 ROOM | 4 ROOM |
| Transactions | 10 | 50 |
| Reported average price per sqm | SGD 7,619 | SGD 7,053 |

The reported difference is:

```text
7,619 - 7,053 = 566 SGD/sqm
```

The reported 50-transaction average is approximately 7.4% lower than the reported 10-transaction average.

Claude attributed this difference to the inclusion of more older, lower-priced-per-square-meter apartments in the larger sample.

A larger sample can provide a more stable estimate, although its representativeness also depends on transaction selection, property characteristics and the period covered.

#### Distribution of Responsibilities

| Operation | Responsible component |
|---|---|
| Natural language understanding | Claude LLM |
| Identification of two towns | Claude LLM |
| Multiple tool call orchestration | Claude LLM |
| MCP parameter generation | Claude LLM |
| Tool execution | FastMCP |
| Government API requests | Python and HTTPX |
| Transaction data retrieval | Singapore Government API |
| Weighted average price per sqm | Python application |
| Average total apartment price | Claude |
| Percentage difference calculation | Claude |
| Market comparison | Claude |
| Final report generation | Claude |

#### Demonstrated Technical Capabilities

- Multiple MCP tool calls.
- AI tool orchestration.
- Dynamic parameter generation.
- Reuse of the same Python function with different parameters.
- Multiple external REST API requests.
- Aggregation of tool results.
- Comparative statistical analysis.
- Percentage calculations.
- Sample size comparison.
- AI-generated market analysis.

---

### 7.5. Example 5 – Advanced Real Estate Analysis and Currency Conversion

#### User Query

> Call my real-estate MCP tool (get_live_singapore_hdb_prices) right now. Don't reuse any earlier results in this chat.
>
> Fetch 4-room flats for Punggol and Tampines with limit 50. Calculate the average, median and range in SGD, convert to EUR with today's SGD/EUR rate, and show the exact date and time (UTC and Singapore) of the fetch.

#### Execution Information

| Property | Value |
|---|---|
| Fetch date | 17 December 2026 |
| UTC time | Approximately 19:34 UTC |
| Singapore time | Approximately 03:34, 18 December 2026 |
| MCP server | real-estate |
| Apartment type | 4 ROOM |
| Transactions per town | 50 |
| Total transactions | 100 |
| MCP tool calls | 2 |
| Real estate data source | Singapore Government Datastore |
| Exchange rate | 1 SGD = 0.6769 EUR |
| Exchange rate source | Revolut |
| Alternative exchange rate | 0.6754 EUR, Wise |
| External exchange rate retrieval | Yes |

#### First MCP Tool Call

```json
{
    "town": "PUNGGOL",
    "flat_type": "4 ROOM",
    "limit": 50
}
```

#### Second MCP Tool Call

```json
{
    "town": "TAMPINES",
    "flat_type": "4 ROOM",
    "limit": 50
}
```

#### Claude Desktop Response

I called your real-estate MCP tool (get_live_singapore_hdb_prices) fresh for both towns, with limit 50 for 4-room flats and no earlier results reused.

Fetch time: 17 December 2026, about 19:34 UTC (03:34 on 18 December, Singapore time). That is the time on my clock right after the calls.

Exchange rate: 1 SGD = 0.6769 EUR, the live rate on Revolut's converter when I searched. Wise's Danish page showed 0.6754, so the euro figures are approximate.

#### Real Estate Price Comparison

| Metric | Punggol (SGD) | Punggol (EUR) | Tampines (SGD) | Tampines (EUR) |
|---|---:|---:|---:|---:|
| Transactions | 50 | — | 50 | — |
| Average price | 678,347 | €459,200 | 692,209 | €468,600 |
| Median price | 660,500 | €447,100 | 693,444 | €469,400 |
| Minimum price | 580,000 | €392,600 | 525,000 | €355,400 |
| Maximum price | 835,000 | €565,200 | 840,000 | €568,600 |

#### Apartment Price Range

| Town | Price range (SGD) | Price range (EUR) |
|---|---:|---:|
| Punggol | 580,000–835,000 | €392,600–€565,200 |
| Tampines | 525,000–840,000 | €355,400–€568,600 |

#### Average Price per Square Meter

| Town | Average price per sqm |
|---|---:|
| Punggol | SGD 7,272 |
| Tampines | SGD 7,053 |

#### Currency Conversion Logic

Claude used the reported exchange rate:

```text
1 SGD = 0.6769 EUR
```

The conversion formula is:

```python
price_eur = price_sgd * exchange_rate
```

For example:

```python
punggol_average_sgd = 678347
exchange_rate = 0.6769

punggol_average_eur = punggol_average_sgd * exchange_rate
```

This calculation is illustrative. Currency conversion is not currently implemented directly in the Python MCP server.

#### AI-Generated Analysis

The average, median and range are my own calculations from the transactions the tool returned.

The tool's average price per sqm was S$7,272 for Punggol and S$7,053 for Tampines.

Tampines is about S$13,900 (2.0%) higher on average and about S$33,000 (5.0%) higher on the median.

Punggol is higher per sqm because its flats are a uniform 91–96 sqm, while many older Tampines flats are 100–133 sqm.

#### Distribution of Responsibilities

| Operation | Responsible component |
|---|---|
| Natural language understanding | Claude LLM |
| Tool selection | Claude LLM |
| Parameter generation | Claude LLM |
| Multiple tool call orchestration | Claude LLM |
| Tool execution | FastMCP |
| Government API requests | Python and HTTPX |
| Transaction data retrieval | Singapore Government API |
| Weighted average price per square meter | Python application |
| Average apartment price | Claude |
| Median apartment price | Claude |
| Minimum and maximum prices | Claude |
| Exchange rate retrieval | Claude using an external source |
| Currency conversion | Claude |
| Execution time reporting | Claude |
| Comparative analysis | Claude |
| Final report generation | Claude |

#### Demonstrated Technical Capabilities

- Natural language understanding.
- Fresh MCP tool execution.
- Multiple tool call orchestration.
- Dynamic parameter generation.
- Government REST API integration.
- Transaction data aggregation.
- Statistical analysis.
- Average and median calculation.
- Minimum and maximum calculation.
- External information retrieval.
- Currency conversion.
- Time zone conversion.
- AI-generated comparative reporting.
- Integration of multiple information sources.

This example demonstrates how cloud-based artificial intelligence can cooperate with a locally executed MCP server and external information sources to perform complex data retrieval and analysis tasks.

The Python application does not currently return an exact API fetch timestamp. The reported execution time was provided by Claude immediately after the tool calls.

---

### 7.6. Summary of All Example Executions

| Example | Functionality | MCP data calls | Transactions | Web search |
|---|---|---:|---:|---|
| Example 1 | Tool discovery | No fresh call confirmed | — | No |
| Example 2 | Basic data retrieval | 1 | 10 | No |
| Example 3 | Default parameter handling | 1 | 5 | No |
| Example 4 | Multiple-town comparison | 2 | 100 | No |
| Example 5 | Advanced analysis and currency conversion | 2 | 100 | Yes |
| Total | | 6 reported data calls | 215 returned records | |

The total transaction count represents records returned across the example executions. Some transactions appear in multiple examples, so this is not a count of unique property transactions.

### 7.7. Summary of Functional Test Results

| Test ID | Test scenario | Expected behavior | Reported result |
|---|---|---|---|
| FT01 | MCP tool discovery | Expected tool is available | PASS |
| FT02 | Parameter schema discovery | Correct parameters and types | PASS |
| FT03 | Required parameter identification | town is required | PASS |
| FT04 | Default parameter identification | 4 ROOM and 5 | PASS |
| FT05 | Single tool execution | MCP function executes | PASS |
| FT06 | Government API integration | Transaction data is returned | PASS |
| FT07 | Town filtering | Requested town is used | PASS |
| FT08 | Apartment type filtering | Requested apartment type is used | PASS |
| FT09 | Transaction limit handling | Requested number of records is returned | PASS |
| FT10 | Default parameter execution | Five four-room transactions are returned | PASS |
| FT11 | Weighted average calculation | Average price per sqm is returned | OUTPUT OBSERVED |
| FT12 | Multiple MCP tool calls | Both towns are queried | PASS |
| FT13 | Result aggregation | Both sets of transactions are analyzed | PASS |
| FT14 | Comparative analysis | Price differences are reported | OUTPUT OBSERVED |
| FT15 | Average apartment price | Arithmetic average is reported | OUTPUT OBSERVED |
| FT16 | Median apartment price | Median is reported | OUTPUT OBSERVED |
| FT17 | Price range calculation | Minimum and maximum are reported | OUTPUT OBSERVED |
| FT18 | Exchange rate retrieval | External exchange rate is reported | OUTPUT OBSERVED |
| FT19 | Currency conversion | EUR prices are reported | OUTPUT OBSERVED |
| FT20 | Time zone reporting | UTC and Singapore times are reported | PASS |
| FT21 | Exact API fetch timestamp | Server-generated timestamp is returned | NOT IMPLEMENTED |

The PASS statuses represent observed functionality according to the reported manual execution results.

OUTPUT OBSERVED indicates that a numerical result was produced, but its accuracy has not been independently verified.

These results do not represent a completed automated test suite.

### 7.8. Overall Execution Result

```mermaid
flowchart TD
    A[User Natural Language Query] --> B[Claude Desktop]
    B --> C[Claude LLM]
    C --> D[Tool Selection and Parameter Generation]
    D --> E[Claude Desktop MCP Client]
    E --> F[Local FastMCP Server]
    F --> G[Python Function]
    G --> H[Singapore Government REST API]
    H --> I[Real Estate Transaction Records]
    I --> J[Python Data Processing]
    J --> K[MCP Tool Response]
    K --> L[Claude Statistical Analysis]
    M[External Exchange Rate Source] --> L
    L --> N[Final Report]
```

The reported executions demonstrate the integration of cloud-based artificial intelligence, local MCP server execution, automatic tool discovery, JSON-RPC communication, dynamic Python parameter passing, asynchronous REST API integration, numerical data processing, multiple tool call orchestration and natural language report generation.

All execution results represent historical examples from 17 December 2026.

Running the same queries later may produce different results because the government dataset and exchange rates can change.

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

### Local Components

The following components run on the user's computer:

- Claude Desktop
- MCP client
- Claude Desktop JSON configuration
- uv
- Python interpreter
- FastMCP server
- HTTPX
- Real estate calculation logic

### Cloud Components

Anthropic's cloud infrastructure hosts the Claude Large Language Model.

The LLM is responsible for:

- Understanding natural language.
- Selecting appropriate MCP tools.
- Generating function parameters.
- Interpreting returned data.
- Performing additional analysis.
- Generating the final answer.

The Python application is not deployed to Anthropic's cloud.

### External Government Infrastructure

Singapore's government infrastructure provides the real estate transaction dataset through its REST API.

The Python application communicates directly with this API over HTTPS.

## 9. Role of the Model Context Protocol

MCP is a standardized protocol that enables AI applications to communicate with external tools and data sources.

In this project, MCP connects Claude Desktop with the local Python application.

Claude Desktop acts as the MCP host and manages the MCP client connection.

FastMCP implements the MCP server.

The communication uses:

- JSON-RPC 2.0 message format.
- Standard input (stdin).
- Standard output (stdout).
- Standard error (stderr) for application logging.

No separate HTTP server is required for local MCP communication.

MCP enables the AI model to discover available tools and request their execution without requiring knowledge of the complete underlying Python implementation.

## 10. MCP Tool Definition

The application exposes the following MCP tool:

```python
@mcp.tool()
async def get_live_singapore_hdb_prices(
    town: str,
    flat_type: str = "4 ROOM",
    limit: int = 5
) -> str:
```

The `@mcp.tool()` decorator registers the Python function as an MCP tool.

FastMCP generates the tool's input schema from the function signature, type annotations and documentation.

### Supported Parameters

| Parameter | Type | Default | Required |
|---|---|---|---|
| town | String | None | Yes |
| flat_type | String | 4 ROOM | No |
| limit | Integer | 5 | No |

### Supported Town Examples

- PUNGGOL
- TAMPINES
- BISHAN
- ANG MO KIO

### Supported Apartment Type Examples

- 3 ROOM
- 4 ROOM
- 5 ROOM
- EXECUTIVE

## 11. Detailed Parameter Passing from Claude Desktop to Python

This section explains how Claude Desktop discovers the Python function, how the Claude LLM generates its parameters, how these parameters are transmitted to the local MCP server and how the Python function receives them.

The process involves several technologies:

- Claude LLM
- Claude Desktop
- MCP client
- JSON-RPC 2.0
- JSON Schema
- Standard input and output
- FastMCP
- Python function arguments
- HTTP REST API query parameters

The protocol messages and internal execution examples below are illustrative representations rather than captured communication logs.

### 11.1. Starting the Python MCP Server

When Claude Desktop starts, it reads the following configuration file:

```text
%APPDATA%\Claude\claude_desktop_config.json
```

The configuration contains:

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

Claude Desktop starts the Windows command interpreter, which executes:

```cmd
uv --directory "%USERPROFILE%\MCP" run --with mcp real_estate_mcp.py
```

uv prepares the Python environment and starts the Python application.

The application creates a FastMCP server:

```python
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Singapore HDB Real Estate Agent")
```

At the end of the Python file, the following code starts the MCP server:

```python
if __name__ == "__main__":
    mcp.run()
```

The server uses stdio communication by default.

Claude Desktop maintains a communication channel with the running Python process.

### 11.2. Automatic MCP Tool Registration

When the Python application starts, FastMCP registers the following function:

```python
@mcp.tool()
async def get_live_singapore_hdb_prices(
    town: str,
    flat_type: str = "4 ROOM",
    limit: int = 5
) -> str:
```

The `@mcp.tool()` decorator tells FastMCP that the function can be called by an MCP client.

FastMCP automatically generates a tool definition using:

- Function name.
- Function documentation.
- Parameter names.
- Python type annotations.
- Default parameter values.
- Required and optional parameter information.

The function name becomes the MCP tool name:

```text
get_live_singapore_hdb_prices
```

The Python function's docstring provides information about the purpose of the tool and the meaning of its parameters.

```python
"""
Queries actual apartment resale transactions from
Singapore's official government database and calculates
the average price per square meter in Singapore Dollars.

Args:
    town: Town to search, e.g. PUNGGOL, TAMPINES,
          BISHAN, ANG MO KIO.
    flat_type: Flat layout type, e.g. 3 ROOM,
               4 ROOM, 5 ROOM, EXECUTIVE.
    limit: Number of recent transactions to analyze.
"""
```

This documentation helps the Claude LLM understand when and how the tool should be used.

### 11.3. MCP Connection Initialization

Before executing tools, the MCP client and server establish a protocol session.

The client sends an initialization request containing information such as:

- Supported MCP protocol version.
- Client capabilities.
- Client identification.

The server returns its supported protocol version, server capabilities and identification.

After the initialization response, the client sends an initialized notification.

The client can then discover and execute available MCP tools.

This initialization process is managed by the MCP client and FastMCP framework.

The Python application does not need to implement the protocol initialization manually.

### 11.4. Automatic Tool Discovery

Claude Desktop sends a JSON-RPC request to the Python MCP server.

An example tool discovery request is:

```json
{
    "jsonrpc": "2.0",
    "id": 1,
    "method": "tools/list"
}
```

The `tools/list` method requests information about the tools registered on the MCP server.

FastMCP returns a response containing the available tools.

A simplified example response is:

```json
{
    "jsonrpc": "2.0",
    "id": 1,
    "result": {
        "tools": [
            {
                "name": "get_live_singapore_hdb_prices",
                "description": "Queries actual apartment resale transactions from Singapore's official government database.",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "town": {
                            "type": "string"
                        },
                        "flat_type": {
                            "type": "string",
                            "default": "4 ROOM"
                        },
                        "limit": {
                            "type": "integer",
                            "default": 5
                        }
                    },
                    "required": [
                        "town"
                    ]
                }
            }
        ]
    }
}
```

Claude Desktop now knows:

- Which tool is available.
- What the tool does.
- Which parameters it accepts.
- Which parameter types are expected.
- Which parameters are required.
- Which default values are available.

Claude Desktop makes this tool information available to the cloud-based Claude LLM.

The Claude LLM does not need access to the complete Python source code.

The tool name, description and input schema provide the information necessary to request a tool execution.

### 11.5. Natural Language Parameter Generation

The user enters the following query in Claude Desktop:

> Fetch the latest 50 four-room HDB apartment resale transactions in Punggol.

Claude Desktop sends the conversation and relevant tool information to the Claude LLM.

The Claude LLM runs in Anthropic's cloud infrastructure.

The LLM analyzes the user's request and identifies the relevant information.

| User input | Generated parameter |
|---|---|
| Punggol | town = PUNGGOL |
| Four-room apartments | flat_type = 4 ROOM |
| Latest 50 transactions | limit = 50 |

The LLM selects the following MCP tool:

```text
get_live_singapore_hdb_prices
```

It generates structured tool arguments:

```json
{
    "town": "PUNGGOL",
    "flat_type": "4 ROOM",
    "limit": 50
}
```

The LLM returns a tool-use request to the host application.

Claude Desktop is responsible for executing the local MCP tool.

The cloud-based Claude LLM does not directly execute the Python application on the user's computer.

### 11.6. Communication Between Claude Desktop and Python

Claude Desktop receives the generated tool arguments and sends an MCP JSON-RPC request to the locally running Python process.

An illustrative request is:

```json
{
    "jsonrpc": "2.0",
    "id": 2,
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

#### JSON-RPC Message Structure

| Field | Description |
|---|---|
| jsonrpc | JSON-RPC protocol version |
| id | Identifier used to correlate the request and response |
| method | MCP protocol operation |
| params | Parameters of the MCP operation |
| name | Name of the MCP tool to execute |
| arguments | Dynamic Python function arguments |
| town | Requested Singapore town |
| flat_type | Requested apartment type |
| limit | Maximum number of transactions |

The JSON-RPC request is transmitted through standard input (`stdin`) to the Python process.

The MCP stdio transport uses newline-delimited JSON messages.

The formatted JSON examples in this document are displayed across multiple lines for readability.

### 11.7. Parameter Passing Architecture

```text
USER
  |
  | Natural language query
  |
  v
CLAUDE DESKTOP
  |
  | Conversation and available tool information
  | HTTPS
  |
  v
CLAUDE LLM (ANTHROPIC CLOUD)
  |
  | Selects MCP tool
  | Generates structured arguments
  |
  | town = PUNGGOL
  | flat_type = 4 ROOM
  | limit = 50
  |
  v
CLAUDE DESKTOP (MCP CLIENT)
  |
  | JSON-RPC tools/call
  | Standard input (stdin)
  |
  v
FASTMCP SERVER (LOCAL PYTHON PROCESS)
  |
  | Identifies requested tool
  | Extracts arguments
  | Validates parameter types
  | Applies default values
  |
  v
PYTHON FUNCTION
  |
  | get_live_singapore_hdb_prices(
  |     town="PUNGGOL",
  |     flat_type="4 ROOM",
  |     limit=50
  | )
  |
  v
SINGAPORE GOVERNMENT REST API
```

### 11.8. Internal FastMCP Parameter Processing

FastMCP automatically performs the following operations:

1. Reads the JSON-RPC message from stdin.
2. Parses the incoming JSON message.
3. Identifies the requested MCP operation.
4. Identifies the requested tool.
5. Extracts the `arguments` object.
6. Validates the parameters against the function schema.
7. Applies default values when optional parameters are omitted.
8. Executes the asynchronous Python function.
9. Receives the function's return value.
10. Packages the result into an MCP response.

Conceptually, FastMCP performs an operation equivalent to:

```python
arguments = {
    "town": "PUNGGOL",
    "flat_type": "4 ROOM",
    "limit": 50
}

result = await get_live_singapore_hdb_prices(**arguments)
```

The `**arguments` expression unpacks the Python dictionary into named function arguments.

This is equivalent to:

```python
result = await get_live_singapore_hdb_prices(
    town="PUNGGOL",
    flat_type="4 ROOM",
    limit=50
)
```

The actual function receives the following values:

```python
town = "PUNGGOL"
flat_type = "4 ROOM"
limit = 50
```

The Python application does not need to manually read or parse incoming JSON-RPC requests.

FastMCP handles the communication protocol and function argument processing automatically.

### 11.9. Required Parameters, Optional Parameters and Default Values

The Python function defines one required parameter and two optional parameters:

```python
async def get_live_singapore_hdb_prices(
    town: str,
    flat_type: str = "4 ROOM",
    limit: int = 5
) -> str:
```

The `town` parameter is required because it does not have a default value.

The `flat_type` and `limit` parameters are optional because default values are defined.

For example, Claude may generate the following arguments:

```json
{
    "town": "PUNGGOL"
}
```

The effective Python function arguments become:

```python
town = "PUNGGOL"
flat_type = "4 ROOM"
limit = 5
```

The execution is conceptually equivalent to:

```python
result = await get_live_singapore_hdb_prices(
    town="PUNGGOL"
)
```

If a required parameter is missing, FastMCP's argument validation should reject the invalid tool call.

For example:

```json
{
    "flat_type": "4 ROOM",
    "limit": 50
}
```

This request is missing the required `town` parameter.

FastMCP also performs type validation based on the function schema.

Some compatible values may be converted during validation, depending on the underlying validation behavior.

However, type validation does not automatically guarantee that a town exists in Singapore or that a transaction limit is within a reasonable range.

These business-level validations can be added to the Python application.

### 11.10. Passing Parameters from Python to the External REST API

Inside the Python function, the received parameters are used to construct the government API request.

The REST API endpoint is:

```python
url = "https://data.gov.sg/api/action/datastore_search"
```

The application creates the HTTP query parameters:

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

The Python function receives:

```python
town = "PUNGGOL"
flat_type = "4 ROOM"
limit = 50
```

After constructing the REST API parameters, the resulting dictionary contains information equivalent to:

```python
{
    "resource_id": "d_8b84c4ee58e3cfc0ece0d773c8ca6abc",
    "limit": 50,
    "sort": "month desc",
    "filters": "{\"town\": \"PUNGGOL\", \"flat_type\": \"4 ROOM\"}"
}
```

The `strip()` method removes unnecessary leading and trailing whitespace.

The `upper()` method converts town names and apartment types to uppercase.

The `json.dumps()` method converts the filter dictionary into a JSON-formatted string.

HTTPX automatically converts the dictionary into URL-encoded HTTP query parameters.

The HTTP GET request is executed asynchronously:

```python
async with httpx.AsyncClient() as client:
    response = await client.get(
        url,
        params=params,
        timeout=10.0
    )
```

The government API receives the request and returns matching real estate transactions.

### 11.11. Different Parameter-Passing Mechanisms

The project uses two principal parameter-passing mechanisms, in addition to the communication between Claude Desktop and the cloud-based LLM.

| Communication | Protocol | Parameter format |
|---|---|---|
| Claude LLM to Claude Desktop | Cloud application communication | Structured tool-use request |
| Claude Desktop to Python | MCP / JSON-RPC / stdio | Function arguments |
| Python to Government API | HTTPS / REST | HTTP query parameters |

The Claude LLM generates the business-level parameters.

FastMCP converts the MCP tool arguments into Python function arguments.

The Python application converts those arguments into REST API query parameters.

HTTPX handles HTTP communication and URL encoding.

### 11.12. Processing the REST API Response

The government API returns a JSON response.

The Python application checks the HTTP response status and parses the JSON:

```python
response.raise_for_status()
data = response.json()
```

The application extracts the transaction records:

```python
records = data.get("result", {}).get("records", [])
```

Each transaction can contain information such as:

```json
{
    "town": "PUNGGOL",
    "flat_type": "4 ROOM",
    "month": "2026-12",
    "resale_price": "650000",
    "floor_area_sqm": "92",
    "block": "123",
    "street_name": "EXAMPLE STREET",
    "storey_range": "10 TO 12"
}
```

The above record is illustrative.

The Python application converts the price and floor area into numerical values:

```python
price = float(r.get("resale_price", 0))
sqm = float(r.get("floor_area_sqm", 0))
```

The application calculates the individual price per square meter:

```python
price_per_sqm = price / sqm
```

It accumulates the total price and total floor area:

```python
total_price += price
total_sqm += sqm
valid_transactions += 1
```

Finally, it calculates the weighted average price per square meter:

```python
avg_price_per_sqm = total_price / total_sqm
```

The application creates a formatted textual summary containing the calculated result and individual transaction details.

### 11.13. Returning the Result to Claude Desktop

After processing the government API response, the Python function returns:

```python
return summary
```

The returned value is a Python string.

FastMCP wraps the returned string in an MCP tool response.

A simplified illustrative response is:

```json
{
    "jsonrpc": "2.0",
    "id": 2,
    "result": {
        "content": [
            {
                "type": "text",
                "text": "Average Price per Square Meter: SGD 7,272 / sqm"
            }
        ],
        "isError": false
    }
}
```

The actual response contains the formatted summary and transaction details returned by the Python function.

The response is transmitted through standard output (`stdout`) to Claude Desktop.

The response ID corresponds to the original request ID, allowing the client to associate the response with the correct tool call.

Claude Desktop receives the result and makes it available to the cloud-based Claude LLM.

The Claude LLM interprets the returned information and generates the final answer.

### 11.14. Multiple MCP Tool Calls

A single user query can require multiple MCP tool executions.

For example:

> Compare 50 four-room HDB resale transactions in Punggol with 50 transactions in Tampines.

Claude identifies that the MCP tool must be executed separately for each town.

The first illustrative JSON-RPC request is:

```json
{
    "jsonrpc": "2.0",
    "id": 3,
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

The second illustrative JSON-RPC request is:

```json
{
    "jsonrpc": "2.0",
    "id": 4,
    "method": "tools/call",
    "params": {
        "name": "get_live_singapore_hdb_prices",
        "arguments": {
            "town": "TAMPINES",
            "flat_type": "4 ROOM",
            "limit": 50
        }
    }
}
```

Both requests execute the same Python function using different arguments.

Conceptually:

```python
punggol_result = await get_live_singapore_hdb_prices(
    town="PUNGGOL",
    flat_type="4 ROOM",
    limit=50
)

tampines_result = await get_live_singapore_hdb_prices(
    town="TAMPINES",
    flat_type="4 ROOM",
    limit=50
)
```

Claude receives both results and can perform additional comparative analysis.

The Python application does not need a separate comparison function.

This demonstrates AI orchestration through multiple MCP tool calls.

### 11.15. Standard Input, Standard Output and Standard Error

The local MCP server uses three standard process communication streams.

| Stream | Direction | Purpose |
|---|---|---|
| stdin | Claude Desktop to Python | Incoming MCP requests |
| stdout | Python to Claude Desktop | Outgoing MCP responses |
| stderr | Python to diagnostic logging | Application logs and warnings |

```text
CLAUDE DESKTOP                     PYTHON MCP SERVER

MCP request  --------------------> stdin

MCP response <-------------------- stdout

Diagnostic logs <----------------- stderr
```

The Python application writes logging messages to standard error:

```python
print(
    f"Logging: Fetching live data for "
    f"{flat_type} in {town}...",
    file=sys.stderr
)
```

Using `stderr` prevents application logs from interfering with the JSON-RPC communication on `stdout`.

Ordinary print statements directed to stdout could corrupt the MCP protocol communication.

FastMCP manages the protocol messages transmitted through stdin and stdout.

### 11.16. Startup Parameters Versus Runtime Parameters

It is important to distinguish between application startup parameters and dynamic MCP tool parameters.

#### Startup Parameters

Startup parameters are defined in the Claude Desktop configuration file:

```json
"args": [
    "/d",
    "/c",
    "uv --directory \"%USERPROFILE%\\MCP\" run --with mcp real_estate_mcp.py"
]
```

These parameters determine how the Python application is started.

They include:

- Working directory.
- Application launcher.
- Dependency options.
- Python script filename.

#### Runtime Parameters

Runtime parameters are generated dynamically by Claude:

```json
{
    "town": "PUNGGOL",
    "flat_type": "4 ROOM",
    "limit": 50
}
```

These parameters determine what the Python application does during a specific tool execution.

| Feature | Startup parameters | Runtime parameters |
|---|---|---|
| Source | Configuration JSON | Claude LLM |
| Destination | CMD and uv | Python function |
| Transport | Command-line arguments | MCP JSON-RPC |
| Frequency | Server startup | Every tool execution |
| Example | --directory, run, --with | town, flat_type, limit |
| Purpose | Start the application | Execute a specific operation |

The configuration file determines how to start the application.

MCP determines which function to execute and which parameters to pass.

### 11.17. Complete Communication Sequence

```mermaid
sequenceDiagram
    actor User
    participant Desktop as Claude Desktop
    participant LLM as Claude LLM - Cloud
    participant MCP as FastMCP - Local
    participant Python as Python Function
    participant API as Singapore Government API

    Desktop->>MCP: Start local MCP process
    Desktop->>MCP: Initialize MCP session
    MCP-->>Desktop: Server capabilities
    Desktop->>MCP: Initialized notification
    Desktop->>MCP: tools/list
    MCP-->>Desktop: Tool definitions and input schemas

    User->>Desktop: Fetch 50 four-room flats in Punggol
    Desktop->>LLM: User query and tool information
    LLM-->>Desktop: Tool name and generated arguments

    Desktop->>MCP: tools/call via stdin
    MCP->>MCP: Validate arguments
    MCP->>Python: Execute function with named arguments

    Python->>API: HTTPS GET with query parameters
    API-->>Python: JSON transaction records

    Python->>Python: Process data and calculate prices
    Python-->>MCP: Return formatted summary
    MCP-->>Desktop: JSON-RPC result via stdout

    Desktop->>LLM: MCP tool result
    LLM->>LLM: Additional statistical analysis
    LLM-->>Desktop: Final natural language response
    Desktop-->>User: Display results
```

### 11.18. Summary of Parameter Passing

The complete parameter flow is:

```text
Natural language user request
            |
            v
Claude LLM
            |
            v
Structured tool arguments
            |
            v
Claude Desktop MCP Client
            |
            v
JSON-RPC tools/call
            |
            v
Python process stdin
            |
            v
FastMCP argument validation
            |
            v
Python function arguments
            |
            v
HTTP REST API query parameters
            |
            v
Singapore Government API
            |
            v
JSON transaction records
            |
            v
Python calculations
            |
            v
FastMCP JSON-RPC response
            |
            v
Python process stdout
            |
            v
Claude Desktop
            |
            v
Claude LLM
            |
            v
Final natural language answer
```

This architecture demonstrates how artificial intelligence can execute custom local Python functions through a standardized communication protocol.

## 12. External REST API

The application communicates with Singapore's official government data service.

### API Endpoint

```text
https://data.gov.sg/api/action/datastore_search
```

### Dataset Resource ID

```text
d_8b84c4ee58e3cfc0ece0d773c8ca6abc
```

### REST API Parameters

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

| Parameter | Purpose |
|---|---|
| resource_id | Identifies the government dataset |
| limit | Maximum number of requested transactions |
| sort | Sorts transactions by month in descending order |
| filters | Filters records by town and apartment type |

The HTTP request is executed asynchronously using HTTPX:

```python
response = await client.get(
    url,
    params=params,
    timeout=10.0
)

response.raise_for_status()
data = response.json()
```

The application extracts transaction records from the returned JSON:

```python
records = data.get("result", {}).get("records", [])
```

The Python application processes the records and calculates the requested real estate information.

## 13. Role of uv

uv is responsible for managing the Python execution environment.

Its main responsibilities include:

- Installing compatible Python versions.
- Resolving Python dependencies.
- Installing required Python packages.
- Creating isolated script environments.
- Executing Python applications.
- Caching dependencies for subsequent executions.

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

uv reads these declarations and automatically prepares the required environment.

A separate `requirements.txt` file is not required.

### Application Startup Command

```cmd
uv --directory "%USERPROFILE%\MCP" run --with mcp real_estate_mcp.py
```

| Command component | Purpose |
|---|---|
| uv | Starts the uv package and environment manager |
| --directory | Defines the working directory |
| %USERPROFILE%\MCP | Defines the local project directory |
| run | Executes the application |
| --with mcp | Requests the MCP dependency |
| real_estate_mcp.py | Defines the Python script to execute |

The `--with mcp` option is retained in the provided startup command. It is redundant because the Python script already declares its MCP dependency.

An alternative command relying only on the inline dependency declarations is:

```cmd
uv --directory "%USERPROFILE%\MCP" run real_estate_mcp.py
```

## 14. Claude Desktop Configuration

The project contains the following generic configuration:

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

### Configuration Parameters

| Parameter | Purpose |
|---|---|
| mcpServers | Contains registered MCP servers |
| real-estate | Identifies this MCP server |
| command | Specifies the executable to start |
| cmd.exe | Windows command interpreter |
| /d | Disables CMD AutoRun commands |
| /c | Executes the supplied command |
| args | Command-line arguments |
| %USERPROFILE% | Resolves the current user's home directory |

### Configuration File Locations

The GitHub repository contains a generic configuration file:

```text
%USERPROFILE%\MCP\claude_desktop_config.json
```

Claude Desktop reads its active configuration from:

```text
%APPDATA%\Claude\claude_desktop_config.json
```

These are two separate files.

The repository configuration must be merged into the active Claude Desktop configuration.

There is no automatic synchronization between these files.

### Application and Tool Names

The project uses three different identifiers.

| Identifier | Value |
|---|---|
| Claude Desktop server identifier | real-estate |
| FastMCP server name | Singapore HDB Real Estate Agent |
| MCP tool name | get_live_singapore_hdb_prices |

The server identifier is defined in the configuration file.

The FastMCP server name is defined in the Python application.

The MCP tool name is derived from the registered Python function.

## 15. Calculation Logic

The Python application processes the returned transaction records.

For each valid transaction, it extracts:

- Resale price.
- Floor area in square meters.
- Transaction month.
- Block number.
- Street name.
- Storey range.

### Individual Price per Square Meter

```python
price_per_sqm = price / sqm
```

### Total Price and Floor Area

```python
total_price += price
total_sqm += sqm
valid_transactions += 1
```

### Weighted Average Price per Square Meter

```python
avg_price_per_sqm = total_price / total_sqm
```

The result is a floor-area-weighted average price per square meter.

For example:

| Apartment | Price (SGD) | Area (sqm) |
|---|---:|---:|
| Apartment 1 | 650,000 | 90 |
| Apartment 2 | 680,000 | 92 |
| Apartment 3 | 690,000 | 88 |
| Total | 2,020,000 | 270 |

The weighted average price per square meter is:

```text
2,020,000 / 270 = 7,481.48 SGD/sqm
```

The result displayed by the Python application would be approximately SGD 7,481 per square meter.

### Additional Statistical Analysis

Additional calculations can be performed by Claude using the returned transaction information:

- Arithmetic average apartment price.
- Median apartment price.
- Minimum apartment price.
- Maximum apartment price.
- Price range.
- Absolute and percentage price differences.
- Currency conversion.
- Comparative market analysis.

These additional calculations are not currently implemented directly in the Python application.

## 16. Application Execution Flow

1. The user starts Claude Desktop.
2. Claude Desktop reads its active JSON configuration.
3. Claude Desktop starts the Windows command interpreter.
4. The command interpreter resolves the environment variables.
5. uv prepares the Python environment.
6. uv starts the Python application.
7. FastMCP registers the available MCP tool.
8. The MCP client and server initialize their communication session.
9. Claude Desktop discovers the tool and its parameter definitions.
10. The user enters a natural language query.
11. Claude processes the query in Anthropic's cloud.
12. Claude selects the appropriate MCP tool.
13. Claude generates structured tool arguments.
14. Claude Desktop sends a JSON-RPC request to FastMCP.
15. FastMCP validates the arguments.
16. FastMCP executes the Python function.
17. Python constructs the government REST API request.
18. HTTPX sends the HTTP GET request.
19. The government API returns transaction records.
20. Python calculates the weighted average price per square meter.
21. Python creates a formatted textual summary.
22. FastMCP returns the result to Claude Desktop.
23. Claude Desktop forwards the result to Claude.
24. Claude performs additional analysis when requested.
25. Claude Desktop displays the final answer.

## 17. Error Handling and Logging

The Python application implements basic error handling for:

- HTTP connection failures.
- HTTP response errors.
- Request timeouts.
- JSON parsing errors.
- Missing transaction records.
- Invalid numerical transaction values.

### REST API Error Handling

```python
try:
    response = await client.get(
        url,
        params=params,
        timeout=10.0
    )

    response.raise_for_status()
    data = response.json()

except Exception as e:
    return (
        "Error retrieving data from Singapore "
        f"Datastore API: {str(e)}"
    )
```

### Missing Transaction Records

```python
records = data.get("result", {}).get("records", [])

if not records:
    return (
        f"No recorded transactions found for "
        f"{flat_type} in '{town}'. "
        "Please check your spelling "
        "(e.g., Tampines, Punggol, Bishan)."
    )
```

### Invalid Numerical Records

The application only includes transactions with positive resale prices and floor areas.

```python
if price > 0 and sqm > 0:
    total_price += price
    total_sqm += sqm
    valid_transactions += 1
```

If no valid transactions remain, the application returns an error message instead of attempting division by zero.

### Application Logging

Application logging is written to standard error:

```python
print(
    f"Logging: Fetching live data for "
    f"{flat_type} in {town}...",
    file=sys.stderr
)
```

Standard output is reserved for MCP protocol communication.

This separation prevents ordinary application logging from interfering with JSON-RPC messages.

The application currently returns API error messages as ordinary textual tool results.

Structured MCP error reporting could be added as a future improvement.

## 18. Testing Strategy

### Installation Testing

Verify that Git, uv and Python are installed correctly.

```cmd
git --version
uv --version
where uv
uv python list --only-installed
```

### Configuration Testing

Verify that Claude Desktop can start the MCP server using the active JSON configuration.

Expected server status:

```text
real-estate: Running
```

### Tool Discovery Testing

Verify that Claude Desktop discovers the registered MCP tool and its parameters.

Expected tool name:

```text
get_live_singapore_hdb_prices
```

### Functional Testing

Verify that the application retrieves matching transactions for supported towns and apartment types.

### Parameter Testing

Verify the behavior of:

- Different town names.
- Different apartment types.
- Different transaction limits.
- Default parameter values.
- Missing required parameters.
- Unsupported town names.
- Lowercase and uppercase input.
- Input containing unnecessary whitespace.

### Example Test Scenarios

| Test case | Input | Expected result |
|---|---|---|
| TC01 | Discover available tools | Real estate MCP tool is available |
| TC02 | PUNGGOL, 4 ROOM, 5 | Up to five matching transactions |
| TC03 | TAMPINES, 4 ROOM, 50 | Up to 50 matching transactions |
| TC04 | PUNGGOL only | Default apartment type and limit |
| TC05 | Invalid town name | No matching transaction message |
| TC06 | Missing town parameter | Argument validation failure |
| TC07 | Lowercase town name | Town name normalized to uppercase |
| TC08 | API unavailable | Error message returned |
| TC09 | Invalid numerical record | Invalid record excluded |
| TC10 | Compare two towns | Two MCP tool calls and comparative analysis |
| TC11 | Request currency conversion | External exchange rate retrieval and conversion |
| TC12 | Verify calculation | Weighted average price per square meter matches expected value |

### API Integration Testing

Verify that:

- The REST API endpoint is accessible.
- Query parameters are correctly generated.
- JSON responses are correctly parsed.
- API failures are handled appropriately.

### Calculation Testing

Verify that:

- Individual prices per square meter are calculated correctly.
- Invalid numerical records are excluded.
- Total prices and floor areas are calculated correctly.
- Weighted average prices per square meter are calculated correctly.
- Claude-generated statistics match independently calculated results.
- Currency conversions use the specified exchange rate.

### End-to-End Testing

Execute the example queries through Claude Desktop and verify that the complete workflow operates correctly.

The five example queries in Section 6 can be used as manual functional and end-to-end test scenarios.

Their reported execution results are documented in Section 7.

The proposed testing strategy includes additional test scenarios that have not yet been executed or automated.

## 19. Troubleshooting

| Problem | Possible solution |
|---|---|
| uv is not recognized | Install uv and restart CMD and Claude Desktop |
| MCP server is not running | Verify the configuration and restart Claude Desktop |
| Python file not found | Verify the project directory in the JSON file |
| FastMCP import error | Verify the declared MCP dependency version |
| No transactions found | Verify the town and apartment type |
| API connection error | Verify internet connectivity and API availability |
| JSON configuration error | Verify JSON syntax and escaped backslashes |
| Server appears inactive | The MCP server may be waiting for incoming requests |
| Tool is not available | Verify server status and restart Claude Desktop |
| Incorrect currency conversion | Verify the exchange rate and its source |
| Configuration changes have no effect | Verify that the active AppData configuration was modified |
| Protocol parsing error | Verify that application logs are written to stderr |
| Missing parameter error | Verify the required tool arguments |
| Incorrect statistical result | Recalculate the result from the original transaction records |

## 20. Security Considerations

- Do not upload personal Claude Desktop preferences to GitHub.
- Do not commit passwords, authentication tokens or API keys.
- Use generic directory paths in the repository configuration.
- Review MCP tool permissions before approving execution.
- Keep Python dependencies updated.
- Validate external API responses.
- Treat external data as untrusted input.
- Do not write application logs to the MCP standard output stream.

The Python application executes locally with the permissions of the current Windows user.

Tool definitions, arguments and returned tool results may be transmitted to Anthropic's cloud as part of the Claude conversation.

The Python application does not require access to personal files, passwords or private databases for its intended real estate data retrieval functionality.

## 21. Limitations

- The provided configuration is designed for Windows.
- An internet connection is required.
- The application retrieves recorded resale transactions, not live property listings.
- Data freshness depends on the government's dataset update frequency.
- Statistical results depend on the requested number of transactions.
- Sorting by transaction month does not guarantee a precise chronological order within the same month.
- Currency conversion requires an additional exchange rate source.
- The Python MCP tool does not independently retrieve exchange rates.
- The Python application does not currently return an exact fetch timestamp.
- The example timestamp was reported by Claude after execution.
- Additional statistics generated by Claude should be independently verified when accuracy is important.
- The Python MCP server is executed locally and is not deployed to a separate cloud service.
- The application does not currently implement pagination.
- The application does not explicitly validate transaction limit ranges.
- The application does not explicitly check the API's application-level success field.
- Dependency versions are constrained but not fully locked.
- The current implementation returns formatted text rather than structured transaction objects.
- The example protocol messages are illustrative and are not captured communication logs.
- The example execution results are historical and have not been independently verified against the raw API responses.

## 22. Potential Future Improvements

### Testing Improvements

- Add automated unit tests.
- Add REST API integration tests.
- Add automated MCP protocol tests.
- Add automated end-to-end tests.
- Add GitHub Actions for continuous integration.
- Add automated numerical accuracy verification.

### Application Improvements

- Add transaction limit validation.
- Add structured JSON responses instead of formatted text.
- Add exact UTC and Singapore fetch timestamps.
- Implement average, median and range calculations directly in Python.
- Integrate an exchange rate REST API.
- Support additional real estate datasets.
- Support historical property price trend analysis.
- Add configurable date range filters.
- Add pagination support.
- Add retry logic for temporary API failures.
- Add structured error handling.
- Add dependency locking.

### Architecture Improvements

- Support Linux and macOS configurations.
- Implement a cloud-deployed MCP server using Streamable HTTP.
- Introduce caching for repeated requests.
- Add structured execution logging.
- Support additional AI applications and MCP clients.

## 23. References

- Model Context Protocol: https://modelcontextprotocol.io/
- Claude Desktop: https://claude.ai/download
- Anthropic: https://www.anthropic.com/
- uv documentation: https://docs.astral.sh/uv/
- Python: https://www.python.org/
- HTTPX: https://www.python-httpx.org/
- JSON-RPC 2.0: https://www.jsonrpc.org/specification
- JSON Schema: https://json-schema.org/
- Singapore Government Data: https://data.gov.sg/
- GitHub: https://github.com/
- Mermaid: https://mermaid.js.org/

## 24. Conclusion

This project demonstrates the integration of cloud-based artificial intelligence, a local MCP server, Python application logic and an external government REST API.

It provides a practical example of how MCP enables AI applications to retrieve external data, execute custom functions and generate meaningful analytical results through natural language interaction.

The project demonstrates several modern AI engineering concepts:

- AI tool integration.
- Model Context Protocol.
- Automatic tool discovery.
- JSON Schema generation.
- Dynamic parameter generation.
- JSON-RPC communication.
- Local interprocess communication.
- Python function argument validation.
- AI orchestration.
- Multiple MCP tool executions.
- Local and cloud integration.
- Asynchronous REST API communication.
- Data processing and statistical analysis.
- External currency conversion.
- Python dependency management.
- Functional and end-to-end testing.

The architecture separates artificial intelligence, protocol communication, application logic and external data retrieval into independent components.

This separation allows the Python MCP server to focus on data retrieval and calculation while Claude provides natural language understanding, tool orchestration and additional analytical capabilities.

The five documented execution examples demonstrate the practical application of these technologies through progressively more complex real estate queries.
