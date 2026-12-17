import datetime as dt
import os
import numpy as np
import pandas as pd
# from util import get_data, plot_data
import util
import marketsimcode
import matplotlib.pyplot as plt
import indicators

def author():
    return 'lzhao340'

def testPolicy(symbol = "JPM", sd=dt.datetime(2008, 1, 1), ed=dt.datetime(2009,12,31), sv = 100000):

    start_date = sd
    end_date = ed
    symbols = [symbol]

    df = util.get_data(symbols, pd.date_range(start_date, end_date))
    df = df.drop('SPY', 1)

    df_trades = df.copy()
    df_trades[symbols] = 0

    order = []
    shares = []
    hold = 0
    flag = 0

    for j in df.columns.values:

        price_sma, bbp, momentum = indicators.indicators(df[j])

        for i in range(len(df.index) - 1):
            if hold == 0:
                if (price_sma[i] < 0 or bbp[i] < 0 or momentum[i] > 1):
                    if flag != 1:
                        df_trades[j][i] = 1000
                        # df_trades['Order'][i] = 'BUY'
                        # df_trades['Shares'][i] = 1000
                        order.append('BUY')
                        shares.append(1000)
                        hold = 1000
                        flag = 1
                    else:
                        df_trades[j][i] = 0
                        # df_trades['Order'][i] = 'Na'
                        # df_trades['Shares'][i] = 0
                        order.append('Na')
                        shares.append(0)
                        hold = 0
                elif (price_sma[i] > 0 or bbp[i] > 1 or momentum[i] < -1):
                    if flag != -1:
                        df_trades[j][i] = -1000
                        # df_trades['Order'][i] = 'SELL'
                        # df_trades['Shares'][i] = 1000
                        order.append('SELL')
                        shares.append(1000)
                        hold = -1000
                        flag = -1
                    else:
                        df_trades[j][i] = 0
                        # df_trades['Order'][i] = 'Na'
                        # df_trades['Shares'][i] = 0
                        order.append('Na')
                        shares.append(0)
                        hold = 0
                else:
                    df_trades[j][i] = 0
                    # df_trades['Order'][i] = 'Na'
                    # df_trades['Shares'][i] = 0
                    order.append('Na')
                    shares.append(0)
                    hold = 0
            elif hold == 1000:
                if (price_sma[i] > 0 or bbp[i] > 1 or momentum[i] < -1):
                    if flag != -1:
                        df_trades[j][i] = -2000
                        # df_trades['Order'][i] = 'SELL'
                        # df_trades['Shares'][i] = 2000
                        order.append('SELL')
                        shares.append(2000)
                        hold = -1000
                        flag = -1
                    else:
                        df_trades[j][i] = 0
                        # df_trades['Order'][i] = 'Na'
                        # df_trades['Shares'][i] = 0
                        order.append('Na')
                        shares.append(0)
                        hold = 0
                else:
                    df_trades[j][i] = 0
                    # df_trades['Order'][i] = 'Na'
                    # df_trades['Shares'][i] = 0
                    order.append('Na')
                    shares.append(0)
                    hold = 1000

            elif hold == -1000:
                if (price_sma[i] < 0 or bbp[i] < 0 or momentum[i] > 1):
                    if flag != 1:
                        df_trades[j][i] = 2000
                        # df_trades['Order'][i] = 'BUY'
                        # df_trades['Shares'][i] = 2000
                        order.append('BUY')
                        shares.append(2000)
                        hold = 1000
                        flag = 1
                    else:
                        df_trades[j][i] = 0
                        # df_trades['Order'][i] = 'Na'
                        # df_trades['Shares'][i] = 0
                        order.append('Na')
                        shares.append(0)
                        hold = -1000
                else:
                    df_trades[j][i] = 0
                    # df_trades['Order'][i] = 'Na'
                    # df_trades['Shares'][i] = 0
                    order.append('Na')
                    shares.append(0)
                    hold = -1000

    order.append('Na')
    shares.append(0)
    # print(len(order))
    # print(len(df_trades.index))
    df_trades['Order'] = order
    df_trades['Shares'] = shares
    df = pd.DataFrame(df_trades.iloc[:,0])
    # print(df)
    return df

def testPolicy1(symbol = "JPM", sd=dt.datetime(2010, 1, 1), ed=dt.datetime(2011,12,31), sv = 100000):

    start_date = sd
    end_date = ed
    symbols = [symbol]

    df = util.get_data(symbols, pd.date_range(start_date, end_date))
    df = df.drop('SPY', 1)
    # df.fillna(method='ffill', inplace=True)
    # df.fillna(method='bfill', inplace=True)
    # print(df)
    df_trades = df.copy()
    df_trades[symbols] = 0

    order = []
    shares = []
    hold = 0
    flag = 0

    for j in df.columns.values:

        price_sma, bbp, momentum = indicators.indicators(df[j])

        for i in range(len(df.index)-1):
            if hold == 0:
                if (price_sma[i]<0 or bbp[i]<0 or momentum[i]>1):
                    if flag != 1:
                        df_trades[j][i] = 1000
                        # df_trades['Order'][i] = 'BUY'
                        # df_trades['Shares'][i] = 1000
                        order.append('BUY')
                        shares.append(1000)
                        hold = 1000
                        flag = 1
                    else:
                        df_trades[j][i] = 0
                        # df_trades['Order'][i] = 'Na'
                        # df_trades['Shares'][i] = 0
                        order.append('Na')
                        shares.append(0)
                        hold = 0
                elif (price_sma[i]>0 or bbp[i]>1 or momentum[i]<-1):
                    if flag != -1:
                        df_trades[j][i] = -1000
                        # df_trades['Order'][i] = 'SELL'
                        # df_trades['Shares'][i] = 1000
                        order.append('SELL')
                        shares.append(1000)
                        hold = -1000
                        flag = -1
                    else:
                        df_trades[j][i] = 0
                        # df_trades['Order'][i] = 'Na'
                        # df_trades['Shares'][i] = 0
                        order.append('Na')
                        shares.append(0)
                        hold = 0
                else:
                    df_trades[j][i] = 0
                    # df_trades['Order'][i] = 'Na'
                    # df_trades['Shares'][i] = 0
                    order.append('Na')
                    shares.append(0)
                    hold = 0
            elif hold == 1000:
                if (price_sma[i]>0 or bbp[i]>1 or momentum[i]<-1):
                    if flag != -1:
                        df_trades[j][i] = -2000
                        # df_trades['Order'][i] = 'SELL'
                        # df_trades['Shares'][i] = 2000
                        order.append('SELL')
                        shares.append(2000)
                        hold = -1000
                        flag = -1
                    else:
                        df_trades[j][i] = 0
                        # df_trades['Order'][i] = 'Na'
                        # df_trades['Shares'][i] = 0
                        order.append('Na')
                        shares.append(0)
                        hold = 0
                else:
                    df_trades[j][i] = 0
                    # df_trades['Order'][i] = 'Na'
                    # df_trades['Shares'][i] = 0
                    order.append('Na')
                    shares.append(0)
                    hold = 1000

            elif hold == -1000:
                if (price_sma[i]<0 or bbp[i]<0 or momentum[i]>1):
                    if flag != 1:
                        df_trades[j][i] = 2000
                        # df_trades['Order'][i] = 'BUY'
                        # df_trades['Shares'][i] = 2000
                        order.append('BUY')
                        shares.append(2000)
                        hold = 1000
                        flag = 1
                    else:
                        df_trades[j][i] = 0
                        # df_trades['Order'][i] = 'Na'
                        # df_trades['Shares'][i] = 0
                        order.append('Na')
                        shares.append(0)
                        hold = -1000
                else:
                    df_trades[j][i] = 0
                    # df_trades['Order'][i] = 'Na'
                    # df_trades['Shares'][i] = 0
                    order.append('Na')
                    shares.append(0)
                    hold = -1000

    order.append('Na')
    shares.append(0)
    # print(len(order))
    # print(len(df_trades.index))
    df_trades['Order'] = order
    df_trades['Shares'] = shares
    # print(df_trades)
    return df_trades

def benchmark(symbol = "JPM", sd=dt.datetime(2008, 1, 1), ed=dt.datetime(2009,12,31), sv = 100000):
    start_date = sd
    end_date = ed
    symbols = [symbol]

    df = util.get_data(symbols, pd.date_range(start_date, end_date))
    df = df.drop('SPY', 1)
    hold = df * 1000
    cash = sv - hold['JPM'][0]
    bench = cash + hold
    return bench

def statistics(port_val):
    value = port_val.values
    dr = port_val.values.copy()                                    #dr:daily return
    dr[1:] = (port_val[1:] / port_val[:-1].values) - 1
    dr[0] = 0
    cr = float((value[-1] / value[0]) - 1)              #cr:Cumulative Return
    adr = dr.mean()                                         #adr:Average Daily Return
    sddr = dr.std()                                         #sddr:Volatility (stdev of daily returns)
    # sr = (dr.mean() / dr.std()) * math.sqrt(252)
    # print(f"Volatility (stdev of daily returns): sddr}")
    # print(f"Average Daily Return: {adr}")
    # print(f"Cumulative Return: {cr}")
    return cr, sddr, adr


if __name__ == "__main__":
    df1 = testPolicy1(symbol = "JPM", sd=dt.datetime(2008, 1, 1), ed=dt.datetime(2009, 12, 31), sv = 100000)
    print(df1)
    # df_trades = df1.iloc[:,0]
    # print(df_trades)
    portvals = marketsimcode.compute_portvals(
                                        orders_file=df1,
                                        start_val=100000,
                                        commission=0,
                                        impact=0)
    portvals_normal = portvals / portvals.iloc[0]
    # # print(portvals_normal)
    bench = benchmark(symbol = "JPM", sd=dt.datetime(2008, 1, 1), ed=dt.datetime(2009,12,31), sv = 100000)
    bench_normal = bench / bench.iloc[0]
    # print(bench_normal)
    #
    plt.plot(bench_normal, 'g')
    plt.plot(portvals_normal,'r')
    plt.xticks(rotation=30)
    plt.title("ManualStrategy, in-sample")
    plt.xlabel("Date")
    plt.ylabel("Normalized Portfolio Value")
    plt.legend(['Benchmark', 'ManualStrategy portfolio(JPM)'])
    plt.savefig('ManualStrategy.png')
    plt.clf()
    #
    # cr1, sddr1, ar1 = statistics(portvals_normal)
    # cr2, sddr2, ar2 = statistics(bench_normal)
    # # print(cr2)
    # # print(cr1)
    # data = {'Theoretically optimal portfolio(JPM)': [cr1,sddr1, ar1], 'Benchmark': [cr2, sddr2, ar2]}
    # stat_df = pd.DataFrame(data, columns= ['Theoretically optimal portfolio(JPM)', 'Benchmark'],
    #                        index= ['Cumulative Return', 'Stdev of Daily Returns', 'Average Daily Return'])
    # stat_df.to_html('statistics.html')