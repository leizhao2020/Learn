import datetime as dt
import os
import numpy as np
import pandas as pd
# from util import get_data, plot_data
import util
import marketsimcode
import matplotlib.pyplot as plt
import indicators
import ManualStrategy as ms
import StrategyLearner as sl


def author():
    return 'lzhao340'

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

def experiment1():

    df1 = ms.testPolicy1(symbol = "JPM", sd=dt.datetime(2010, 1, 1), ed=dt.datetime(2011,12,31), sv = 100000)

    # print(df1)

    ms_portvals = marketsimcode.compute_portvals(
                                                orders_file=df1,
                                                start_val=100000,
                                                commission=9.95,
                                                impact=0.005)
    ms_portvals_normal = ms_portvals / ms_portvals.iloc[0]
    # print(ms_portvals_normal)
    bench = benchmark(symbol = "JPM", sd=dt.datetime(2010, 1, 1), ed=dt.datetime(2011,12,31), sv = 100000)
    bench_normal = bench / bench.iloc[0]

    learner = sl.StrategyLearner(verbose=False, commission=9.95, impact=0.005)
    learner.add_evidence(symbol = "JPM", sd=dt.datetime(2008, 1, 1), ed=dt.datetime(2009,12,31), sv = 100000)
    df2 = learner.testPolicy1(symbol = "JPM", sd=dt.datetime(2008, 1, 1), ed=dt.datetime(2009,12,31), sv = 100000)


    sl_portvals = marketsimcode.compute_portvals(
                                                orders_file=df2,
                                                start_val=100000,
                                                commission=9.95,
                                                impact=0.005)
    sl_portvals_normal = sl_portvals / sl_portvals.iloc[0]
        # print(sl_portvals_normal)
    plt.plot(bench_normal, 'g')
    plt.plot(ms_portvals_normal,'r')
    for index, row in df1.iterrows():

        order = row['Order']

        if order == 'BUY':
            plt.vlines(index,0.5, 1.8, 'b')
        elif order == 'SELL':
            plt.vlines(index,0.5, 1.8, 'k')

        else:
            pass
    plt.xticks(rotation=30)
    plt.ylim([0.5,1.8])
    plt.title("ManualStrategy, out-of-sample")
    plt.xlabel("Date")
    plt.ylabel("Normalized Portfolio Value")
    plt.legend(['Benchmark', 'ManualStrategy portfolio(JPM)'])
    plt.savefig('chart-2.png')
    plt.clf()

    cr1, sddr1, ar1 = statistics(ms_portvals_normal)
    cr2, sddr2, ar2 = statistics(bench_normal)
    # print(cr2)
    # print(cr1)
    data = {'ManualStrategy, Out-of-sample': [cr1,sddr1, ar1], 'Benchmark': [cr2, sddr2, ar2]}
    stat_df = pd.DataFrame(data, columns= ['ManualStrategy, Out-of-sample', 'Benchmark'],
                           index= ['Cumulative Return', 'Stdev of Daily Returns', 'Average Daily Return'])
    stat_df.to_html('statistics-2.html')

if __name__ == "__main__":
    experiment1()