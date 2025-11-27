import akshare as ak

stock_profit_forecast_em_df = ak.stock_profit_forecast_em()
print(stock_profit_forecast_em_df.columns)
print(stock_profit_forecast_em_df.iloc[:,1:4])