from alpaca.trading.client import TradingClient
from alpaca.trading.requests import GetAssetsRequest
from alpaca.trading.enums import AssetClass
import json

trading_client = TradingClient('PKED2N5P6KFDMPZN2NEY5DE7MN', '3WSTkx2TS9SaCTqr6ohBeYQdaLFgsFMCrCowkufRAN5C')

# Get our account information.
account = trading_client.get_account()

search_params = GetAssetsRequest(asset_class=AssetClass.US_EQUITY)

assets = trading_client.get_all_assets(search_params)

tradeable_assets = {}

iex = {}

for asset in assets:
    if asset.tradable and "ETF" not in asset.name and "ETN" not in asset.name and "Fund" not in asset.name:
        tradeable_assets[asset.symbol] = asset.name
        
    

print(len(tradeable_assets.keys()))

# ***** There are 12512 tradeable equities on alpaca. that is a massive state. Maybe I shrink it a little. *****

with open("tradeable_assets.json", "w") as file:
    json.dump(tradeable_assets, file)
# Check if our account is restricted from trading.
# if account.trading_blocked:
#     print('Account is currently restricted from trading.')

# # Check how much money we can use to open new positions.
# print('${} is available as buying power.'.format(account.buying_power))

# print('account info:')
# print(account)