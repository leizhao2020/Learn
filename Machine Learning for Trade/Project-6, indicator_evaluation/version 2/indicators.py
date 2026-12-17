import datetime as dt
import os
import numpy as np
import pandas as pd
# from util import get_data, plot_data
import util
import marketsimcode
import matplotlib.pyplot as plt

def author():
    return 'lzhao340'

def indicators(symbol = "JPM", sd=dt.datetime(2008, 1, 1), ed=dt.datetime(2009,12,31), sv = 100000):
    start_date = sd
    end_date = ed
    symbols = [symbol]

    price = util.get_data(symbols, pd.date_range(start_date, end_date))
    price = price.drop('SPY', 1)
    price_normal = price / price.iloc[0]

    window = 20
    sma = price_normal.rolling(window=window).mean()
    price_sma = (price_normal / sma)-1
    plt.plot(price_normal, 'g')
    plt.plot(sma,'b')
    plt.plot(price_sma, 'r')

    plt.xticks(rotation=30)
    plt.title("Price/SMA")
    plt.xlabel("Date")
    plt.ylabel("Normalized Price")
    plt.legend(['Price', 'SMA', 'Price/SMA'])
    plt.savefig('Price-SMA.png')
    plt.clf()

    std = price_normal.rolling(window=window).std()
    upper = sma + 2*std
    lower = sma - 2*std

    bbp = (price_normal - lower) / (upper - lower)
    plt.plot(price_normal, 'g')
    plt.plot(upper, 'b')
    plt.plot(lower, 'y')
    plt.xticks(rotation=30)
    plt.title("BB_band")
    plt.xlabel("Date")
    plt.ylabel("Normalized Price")
    plt.legend(['Price', 'Upper', 'Lower'])
    plt.savefig('BB_band.png')
    plt.clf()


    plt.plot(bbp, 'r')
    plt.plot(price_normal, 'g')
    plt.plot(upper, 'b')
    plt.plot(lower, 'y')
    plt.xticks(rotation=30)
    plt.title("%B")
    plt.xlabel("Date")
    plt.ylabel("Normalized Price")
    plt.legend(['Price', 'Upper', 'Lower','%B'])
    plt.savefig('BBP.png')
    plt.clf()

    momentum = (price_normal / price_normal.shift(window)) - 1
    plt.plot(price_normal, 'g')
    plt.plot(price_sma, 'y')
    plt.plot(momentum, 'r')
    plt.xticks(rotation=30)
    plt.title("Momentum")
    plt.xlabel("Date")
    plt.ylabel("Normalized Price")
    plt.legend(['Price', 'Price/SMA', 'Momentum'])
    plt.savefig('Momentum.png')
    plt.clf()

    ema = price_normal.ewm(span=window,adjust=False).mean()
    plt.plot(price_normal, 'g')
    plt.plot(ema, 'r')
    plt.xticks(rotation=30)
    plt.title("EMA")
    plt.xlabel("Date")
    plt.ylabel("Normalized Price")
    plt.legend(['Price', 'EMA'])
    plt.savefig('EMA.png')
    plt.clf()

    ema12 = price_normal.ewm(span=12,adjust=False).mean()
    ema26 = price_normal.ewm(span=26,adjust=False).mean()
    macd = ema12 - ema26
    macd_trigger = macd.ewm(span=9,adjust=False).mean()
    plt.plot(price_normal, 'g')
    plt.plot(ema12, 'b')
    plt.plot(ema26, 'y')
    plt.plot(macd,'c')
    plt.plot(macd_trigger, 'r')
    plt.xticks(rotation=30)
    plt.title("MACD")
    plt.xlabel("Date")
    plt.ylabel("Normalized Price")
    plt.legend(['Price', 'EMA12', 'EMA26', 'MACD', 'MACD-trigger'])
    plt.savefig('MACD.png')
    plt.clf()

    return price_sma, bbp, momentum, ema, macd_trigger





if __name__ == "__main__":
    indicators()