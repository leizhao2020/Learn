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

def indicators(data):

    price = data
    price_normal = price / price.iloc[0]

    window = 10
    sma = price_normal.rolling(window=window).mean()
    price_sma = (price_normal / sma)-1

    std = price_normal.rolling(window=window).std()
    upper = sma + 2*std
    lower = sma - 2*std
    bbp = (price_normal - lower) / (upper - lower)

    ema12 = price_normal.ewm(span=12,adjust=False).mean()
    ema26 = price_normal.ewm(span=26,adjust=False).mean()
    macd = ema12 - ema26
    signal = macd.ewm(span=9,adjust=False).mean()
    macd_trigger = macd - signal

    momentum = (price_normal/price_normal.shift(window))-1

    return price_sma, bbp, momentum

if __name__ == "__main__":
    indicators()