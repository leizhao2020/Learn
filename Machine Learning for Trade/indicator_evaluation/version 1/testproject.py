import datetime as dt
import os
import numpy as np
import pandas as pd
# from util import get_data, plot_data
import util
import marketsimcode
import matplotlib.pyplot as plt
import TheoreticallyOptimalStrategy as tos
import indicators

def author():
    return 'lzhao340'

if __name__ == "__main__":
    df1 = tos.testPolicy(symbol = "JPM", sd=dt.datetime(2008, 1, 1),
                     ed=dt.datetime(2009,12,31), sv = 100000)
    # print(df1)
    df_trades = df1.iloc[:, 0]
    portvals = marketsimcode.compute_portvals(
                                        orders_file=df1,
                                        start_val=100000,
                                        commission=0,
                                        impact=0)
    portvals_normal = portvals / portvals.iloc[0]
    # print(portvals_normal)
    bench = tos.benchmark(symbol = "JPM", sd=dt.datetime(2008, 1, 1), ed=dt.datetime(2009,12,31), sv = 100000)
    bench_normal = bench / bench.iloc[0]
    # print(bench_normal)

    plt.plot(bench_normal, 'g')
    plt.plot(portvals_normal,'r')
    plt.xticks(rotation=30)
    plt.title("Theoretically Optimal Strategy")
    plt.xlabel("Date")
    plt.ylabel("Normalized Portfolio Value")
    plt.legend(['Benchmark', 'Theoretically optimal portfolio(JPM)'])
    plt.savefig('Theoretically Optimal Strategy.png')
    plt.clf()

    cr1, sddr1, ar1 = tos.statistics(portvals_normal)
    cr2, sddr2, ar2 = tos.statistics(bench_normal)
    # print(cr2)
    # print(cr1)
    data = {'Theoretically optimal portfolio(JPM)': [cr1,sddr1, ar1], 'Benchmark': [cr2, sddr2, ar2]}
    stat_df = pd.DataFrame(data, columns= ['Theoretically optimal portfolio(JPM)', 'Benchmark'],
                           index= ['Cumulative Return', 'Stdev of Daily Returns', 'Average Daily Return'])
    stat_df.to_html('statistics.html')

    indicators.indicators()

    author()