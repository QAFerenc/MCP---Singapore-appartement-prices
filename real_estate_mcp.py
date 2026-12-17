
# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "mcp[cli]>=1.0.0,<2.0.0",
#     "httpx>=0.27.0",
# ]
# ///

import sys
import json
import httpx
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Singapore HDB Real Estate Agent")


@mcp.tool()
async def get_live_singapore_hdb_prices(
    town: str,
    flat_type: str = "4 ROOM",
    limit: int = 5
) -> str:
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

    url = "https://data.gov.sg/api/action/datastore_search"

    params = {
        "resource_id": "d_8b84c4ee58e3cfc0ece0d773c8ca6abc",
        "limit": limit,
        "sort": "month desc",
        "filters": json.dumps({
            "town": town.strip().upper(),
            "flat_type": flat_type.strip().upper()
        })
    }

    print(
        f"Logging: Fetching live data for "
        f"{flat_type} in {town}...",
        file=sys.stderr
    )

    async with httpx.AsyncClient() as client:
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

    records = data.get("result", {}).get("records", [])

    if not records:
        return (
            f"No recorded transactions found for "
            f"{flat_type} in '{town}'. "
            "Please check your spelling "
            "(e.g., Tampines, Punggol, Bishan)."
        )

    total_price = 0.0
    total_sqm = 0.0
    valid_transactions = 0
    sample_deals = []

    for r in records:
        try:
            price = float(r.get("resale_price", 0))
            sqm = float(r.get("floor_area_sqm", 0))
            month = r.get("month", "Unknown Month")

            if price > 0 and sqm > 0:

                total_price += price
                total_sqm += sqm
                valid_transactions += 1

                block = r.get("block", "")
                street = r.get("street_name", "")
                storey = r.get("storey_range", "")

                address = f"Blk {block} {street} ({storey})"

                price_per_sqm = price / sqm

                sample_deals.append(
                    f"- Sold in {month}: {sqm} sqm flat "
                    f"for SGD {price:,} "
                    f"(SGD {round(price_per_sqm):,} per sqm) "
                    f"at {address}"
                )

        except Exception as parse_err:
            print(
                "Logging Warning: Failed to parse record: "
                f"{str(parse_err)}",
                file=sys.stderr
            )

    if valid_transactions == 0:
        return (
            "Found records, but none contained "
            "valid price/sqm numerical data."
        )

    avg_price_per_sqm = total_price / total_sqm

    summary = (
        "**Connected to Singapore Government Datastore API!**\n\n"
        f"**Real Estate Analysis for "
        f"{flat_type.upper()} in {town.upper()}**\n\n"
        f"- Analyzed {valid_transactions} "
        "actual resale transactions.\n"
        f"- **Average Price per Square Meter: "
        f"SGD {round(avg_price_per_sqm):,} / sqm**\n\n"
        "**Recent Recorded Resale Transactions:**\n"
        + "\n".join(sample_deals)
    )

    return summary


if __name__ == "__main__":
    mcp.run()
