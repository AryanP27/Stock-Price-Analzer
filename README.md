# Stock-Price-Analzer
This is a stock price analyzer bot that I made.

Fetch_data.py is used to get data from Yahoo Finance, (yfinance), and puts it into a CSV file. All you have to do is give it a stock ticker symbol and enter a time frame and it will collect the data. I have already provided a file for your use case called AAPL_data.csv. After this, all you have to do is run SPA.py.

SPA.py reads the data from the CSV file and preforms calculations to find out the relative strength index, (RSI), for your stock and creates three visual models for you. The first one will be the close price, the second will be the volume of stock sold, and finally the third one will show the RSI.

*Quick note* RSI is an indicator that shows how fast a stocks price has changed. This lets you see if a stock is overbought or oversold. Using this, you can see if the RSI is too high or too low, and based on that you can decide whether to buy or sell.
