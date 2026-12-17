# MCP---Singapore-appartement-prices
Project queries real time Singapore appartement prices by using MCP

Try it as :

1. Replace directory names with your local ones in file claude_desktop_config.json
2. Start the MCP server as

    uv --directory "%USERPROFILE%\Downloads" run --with mcp real_estate_mcp.py

3. Start Claude Desktop
4. Run a query from Singapore real time appartment database.

An example query :

   Call my real-estate MCP tool (get_live_singapore_hdb_prices) right now. Don't reuse any earlier results in this chat.  
   Fetch     4-room flats for Punggol and Tampines with limit 50. Calculate the average, median and range in SGD, convert to 
   EUR with        today's SGD/EUR rate, and show the exact date and time (UTC and Singapore) of the fetch.

Answer :

I called your real-estate MCP tool (get_live_singapore_hdb_prices) fresh for both towns, with limit 50 for 4-room flats and no earlier results reused.

Fetch time: 17 December 2026, about 19:34 UTC (03:34 on 18 December, Singapore time). That is the time on my clock right after the calls.

Exchange rate: 1 SGD = 0.6769 EUR, the live rate on Revolut's converter when I searched. Wise's Danish page showed 0.6754, so the euro figures are approximate. revolut wise

4-room,               	Punggol (SGD)	      Punggol (EUR)	        Tampines (SGD)	         Tampines (EUR)
50 latest sales
Average	                    678,347	           €459,200	             692,209	                €468,600
Median	                    660,500	           €447,100	             693,444	                €469,400
Range            	    580,000 – 835,000	   €392,600 – €565,200	  525,000 – 840,000	     €355,400 – €568,600

The average, median and range are my own calculations from the transactions the tool returned. The tool's average price per sqm was S$7,272 for Punggol and S$7,053 for Tampines.

Tampines is about S$13,900 (2.0%) higher on average and about S$33,000 (5.0%) higher on the median. Punggol is higher per sqm because its flats are a uniform 91–96 sqm, while many older Tampines flats are 100–133 sqm.


   ddddddsdfrgergreg
