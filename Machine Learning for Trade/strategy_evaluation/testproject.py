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
import experiment1 as e1
import experiment2 as e2

def author():
    return 'lzhao340'

if __name__ == "__main__":
    df_trades = ms.testPolicy(symbol="JPM", sd=dt.datetime(2008, 1, 1),
                     ed=dt.datetime(2009, 12, 31), sv=100000)

    # print(df_trades)
    learner = sl.StrategyLearner(verbose=False, commission=9.95, impact=0.005)
    learner.add_evidence(symbol="JPM", sd=dt.datetime(2008, 1, 1), ed=dt.datetime(2009, 12, 31), sv=100000)
    df_trades = learner.testPolicy(symbol="JPM", sd=dt.datetime(2010, 1, 1), ed=dt.datetime(2011, 12, 31), sv=100000)
    # print(df_trades)
    e1.experiment1()
    e2.experiment2()

    author()

