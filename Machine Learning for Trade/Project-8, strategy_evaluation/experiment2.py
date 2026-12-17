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

def sl_impact(impact):

    learner = sl.StrategyLearner(verbose=False, commission=0, impact=impact)
    learner.add_evidence(symbol="JPM", sd=dt.datetime(2008, 1, 1), ed=dt.datetime(2009, 12, 31), sv=100000)
    df2 = learner.testPolicy1(symbol="JPM", sd=dt.datetime(2008, 1, 1), ed=dt.datetime(2009, 12, 31), sv=100000)

    sl_portvals = marketsimcode.compute_portvals(
            orders_file=df2,
            start_val=100000,
            commission=0,
            impact=impact)
    sl_portvals_normal = sl_portvals / sl_portvals.iloc[0]
    return sl_portvals_normal

def experiment2():
    df0 = sl_impact(0)
    df1 = sl_impact(0.5)
    df2 = sl_impact(0.05)
    df3 = sl_impact(0.005)
    df4 = sl_impact(0.0005)

    plt.plot(df0, 'g')
        # plt.plot(df1, 'r')
    plt.plot(df2, 'b')
    plt.plot(df3, 'y')
    plt.plot(df4, 'c')
    plt.xticks(rotation=30)
    plt.title("Experiment-2")
    plt.xlabel("Date")
    plt.ylabel("Normalized Portfolio Value")
    plt.legend(['impact=0', 'impact=0.05', 'impact=0.005', 'impact=0.0005'])
    plt.savefig('Experiment-2.png')
    plt.clf()

if __name__ == "__main__":
    experiment2()