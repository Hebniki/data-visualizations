# G10 real income per capita, 1960–2025

Interactive chart of real GDP per person for the G10 countries plus Denmark and Spain since 2000 (history back to 1960), all from the World Bank's World Development Indicators:

- `NY.GDP.PCAP.KD`: GDP per capita, constant 2015 US$ (1960–2025): growth index and constant-dollar levels
- `NY.GDP.PCAP.PP.KD`: GDP per capita, PPP, constant 2021 international $ (1990–2025): comparable levels

Open `index.html` in a browser. To refresh the data: `python3 build_data.py` (fetches from the World Bank API, writes `data.json`, injects it into `template.html` → `index.html`).
