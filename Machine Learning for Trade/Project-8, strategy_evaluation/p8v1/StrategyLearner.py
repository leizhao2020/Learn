""""""
import numpy as np

"""  		  	   		   	 		  		  		    	 		 		   		 		  
Template for implementing StrategyLearner  (c) 2016 Tucker Balch  		  	   		   	 		  		  		    	 		 		   		 		  
  		  	   		   	 		  		  		    	 		 		   		 		  
Copyright 2018, Georgia Institute of Technology (Georgia Tech)  		  	   		   	 		  		  		    	 		 		   		 		  
Atlanta, Georgia 30332  		  	   		   	 		  		  		    	 		 		   		 		  
All Rights Reserved  		  	   		   	 		  		  		    	 		 		   		 		  
  		  	   		   	 		  		  		    	 		 		   		 		  
Template code for CS 4646/7646  		  	   		   	 		  		  		    	 		 		   		 		  
  		  	   		   	 		  		  		    	 		 		   		 		  
Georgia Tech asserts copyright ownership of this template and all derivative  		  	   		   	 		  		  		    	 		 		   		 		  
works, including solutions to the projects assigned in this course. Students  		  	   		   	 		  		  		    	 		 		   		 		  
and other users of this template code are advised not to share it with others  		  	   		   	 		  		  		    	 		 		   		 		  
or to make it available on publicly viewable websites including repositories  		  	   		   	 		  		  		    	 		 		   		 		  
such as github and gitlab.  This copyright statement should not be removed  		  	   		   	 		  		  		    	 		 		   		 		  
or edited.  		  	   		   	 		  		  		    	 		 		   		 		  
  		  	   		   	 		  		  		    	 		 		   		 		  
We do grant permission to share solutions privately with non-students such  		  	   		   	 		  		  		    	 		 		   		 		  
as potential employers. However, sharing with other current or future  		  	   		   	 		  		  		    	 		 		   		 		  
students of CS 7646 is prohibited and subject to being investigated as a  		  	   		   	 		  		  		    	 		 		   		 		  
GT honor code violation.  		  	   		   	 		  		  		    	 		 		   		 		  
  		  	   		   	 		  		  		    	 		 		   		 		  
-----do not edit anything above this line---  		  	   		   	 		  		  		    	 		 		   		 		  
  		  	   		   	 		  		  		    	 		 		   		 		  
Student Name: Tucker Balch (replace with your name)  		  	   		   	 		  		  		    	 		 		   		 		  
GT User ID: tb34 (replace with your User ID)  		  	   		   	 		  		  		    	 		 		   		 		  
GT ID: 900897987 (replace with your GT ID)  		  	   		   	 		  		  		    	 		 		   		 		  
"""  		  	   		   	 		  		  		    	 		 		   		 		  
  		  	   		   	 		  		  		    	 		 		   		 		  
import datetime as dt  		  	   		   	 		  		  		    	 		 		   		 		  
import random  		  	   		   	 		  		  		    	 		 		   		 		  
  		  	   		   	 		  		  		    	 		 		   		 		  
import pandas as pd  		  	   		   	 		  		  		    	 		 		   		 		  
import util as ut

import marketsimcode
import matplotlib.pyplot as plt
import indicators
import RTLearner as rl
import BagLearner as bl

  		  	   		   	 		  		  		    	 		 		   		 		  
class StrategyLearner(object):  		  	   		   	 		  		  		    	 		 		   		 		  
    """  		  	   		   	 		  		  		    	 		 		   		 		  
    A strategy learner that can learn a trading policy using the same indicators used in ManualStrategy.  		  	   		   	 		  		  		    	 		 		   		 		  
  		  	   		   	 		  		  		    	 		 		   		 		  
    :param verbose: If “verbose” is True, your code can print out information for debugging.  		  	   		   	 		  		  		    	 		 		   		 		  
        If verbose = False your code should not generate ANY output.  		  	   		   	 		  		  		    	 		 		   		 		  
    :type verbose: bool  		  	   		   	 		  		  		    	 		 		   		 		  
    :param impact: The market impact of each transaction, defaults to 0.0  		  	   		   	 		  		  		    	 		 		   		 		  
    :type impact: float  		  	   		   	 		  		  		    	 		 		   		 		  
    :param commission: The commission amount charged, defaults to 0.0  		  	   		   	 		  		  		    	 		 		   		 		  
    :type commission: float  		  	   		   	 		  		  		    	 		 		   		 		  
    """  		  	   		   	 		  		  		    	 		 		   		 		  
    # constructor  		  	   		   	 		  		  		    	 		 		   		 		  

    def __init__(self, verbose=False, impact=0.005, commission=9.95):
        """  		  	   		   	 		  		  		    	 		 		   		 		  
        Constructor method  		  	   		   	 		  		  		    	 		 		   		 		  
        """  		  	   		   	 		  		  		    	 		 		   		 		  
        self.verbose = verbose  		  	   		   	 		  		  		    	 		 		   		 		  
        self.impact = impact  		  	   		   	 		  		  		    	 		 		   		 		  
        self.commission = commission
        # self.learner = rl.RTLearner(leaf_size = 10, verbose=False)
        self.learner = bl.BagLearner(kwargs = {'leaf_size' : 15}, bags = 20, boost = False, verbose=False)

# this method should create a QLearner, and train it for trading
    def add_evidence(  		  	   		   	 		  		  		    	 		 		   		 		  
        self,  		  	   		   	 		  		  		    	 		 		   		 		  
        symbol="JPM",
        sd=dt.datetime(2008, 1, 1),  		  	   		   	 		  		  		    	 		 		   		 		  
        ed=dt.datetime(2009, 1, 1),
        sv=10000,  		  	   		   	 		  		  		    	 		 		   		 		  
    ):  		  	   		   	 		  		  		    	 		 		   		 		  
        """  		  	   		   	 		  		  		    	 		 		   		 		  
        Trains your strategy learner over a given time frame.  		  	   		   	 		  		  		    	 		 		   		 		  
  		  	   		   	 		  		  		    	 		 		   		 		  
        :param symbol: The stock symbol to train on  		  	   		   	 		  		  		    	 		 		   		 		  
        :type symbol: str  		  	   		   	 		  		  		    	 		 		   		 		  
        :param sd: A datetime object that represents the start date, defaults to 1/1/2008  		  	   		   	 		  		  		    	 		 		   		 		  
        :type sd: datetime  		  	   		   	 		  		  		    	 		 		   		 		  
        :param ed: A datetime object that represents the end date, defaults to 1/1/2009  		  	   		   	 		  		  		    	 		 		   		 		  
        :type ed: datetime  		  	   		   	 		  		  		    	 		 		   		 		  
        :param sv: The starting value of the portfolio  		  	   		   	 		  		  		    	 		 		   		 		  
        :type sv: int  		  	   		   	 		  		  		    	 		 		   		 		  
        """  		  	   		   	 		  		  		    	 		 		   		 		  
  		  	   		   	 		  		  		    	 		 		   		 		  
        # add your code to do learning here  		  	   		   	 		  		  		    	 		 		   		 		  
        start_date = sd
        end_date = ed
        symbols = [symbol]

        df = ut.get_data(symbols, pd.date_range(start_date, end_date))
        df = df.drop('SPY', 1)
        x_train = df.copy()
        y_train = df.copy()
        YBUY = 0.02
        YSELL = -0.02
        ret = df.copy()
        # ret.fillna(0, inplace=True)

        # print(ret)
        # ret = np.array(ret)
        # print(ret)
        # print(len(df))
        data = pd.DataFrame()
        for j in df.columns.values:

            price_sma, bbp, momentum = indicators.indicators(df[j])
            data['price_sma'] = price_sma
            data['bbp'] = bbp
            data['momentum'] = momentum

            for i in range(len(df.index)-10):



                if (ret[j][i+5]/ret[j][i] -1) > YBUY:
                    y_train[j][i] = 1  # LONG

                elif (ret[j][i+5]/ret[j][i] -1) < YSELL:
                    y_train[j][i] = -1  # SHORT
                else:
                    y_train[j][i] = 0  # CASH

        data['y'] = y_train.values
        # data.fillna(0, inplace=True)
        data.fillna(method='ffill', inplace=True)
        data.fillna(method='bfill', inplace=True)
        data = np.array(data)
        x = data[:,0:2]
        y = data[:,-1]
        # print(x)
        # print(y)
        self.learner.add_evidence(x, y)

        # example usage of the old backward compatible util function  		  	   		   	 		  		  		    	 		 		   		 		  
        # syms = [symbol]
        # dates = pd.date_range(sd, ed)
        # prices_all = ut.get_data(syms, dates)  # automatically adds SPY
        # prices = prices_all[syms]  # only portfolio symbols
        # prices_SPY = prices_all["SPY"]  # only SPY, for comparison later
        if self.verbose:  		  	   		   	 		  		  		    	 		 		   		 		  
            print(prices)  		  	   		   	 		  		  		    	 		 		   		 		  
  		  	   		   	 		  		  		    	 		 		   		 		  
        # example use with new colname  		  	   		   	 		  		  		    	 		 		   		 		  
        # volume_all = ut.get_data(
        #     syms, dates, colname="Volume"
        # )  # automatically adds SPY
        # volume = volume_all[syms]  # only portfolio symbols
        # volume_SPY = volume_all["SPY"]  # only SPY, for comparison later
        if self.verbose:  		  	   		   	 		  		  		    	 		 		   		 		  
            print(volume)  		  	   		   	 		  		  		    	 		 		   		 		  
  		  	   		   	 		  		  		    	 		 		   		 		  
    # this method should use the existing policy and test it against new data  		  	   		   	 		  		  		    	 		 		   		 		  
    def testPolicy(  		  	   		   	 		  		  		    	 		 		   		 		  
        self,  		  	   		   	 		  		  		    	 		 		   		 		  
        symbol="IBM",  		  	   		   	 		  		  		    	 		 		   		 		  
        sd=dt.datetime(2009, 1, 1),  		  	   		   	 		  		  		    	 		 		   		 		  
        ed=dt.datetime(2010, 1, 1),  		  	   		   	 		  		  		    	 		 		   		 		  
        sv=10000,  		  	   		   	 		  		  		    	 		 		   		 		  
    ):  		  	   		   	 		  		  		    	 		 		   		 		  
        """  		  	   		   	 		  		  		    	 		 		   		 		  
        Tests your learner using data outside of the training data  		  	   		   	 		  		  		    	 		 		   		 		  
  		  	   		   	 		  		  		    	 		 		   		 		  
        :param symbol: The stock symbol that you trained on on  		  	   		   	 		  		  		    	 		 		   		 		  
        :type symbol: str  		  	   		   	 		  		  		    	 		 		   		 		  
        :param sd: A datetime object that represents the start date, defaults to 1/1/2008  		  	   		   	 		  		  		    	 		 		   		 		  
        :type sd: datetime  		  	   		   	 		  		  		    	 		 		   		 		  
        :param ed: A datetime object that represents the end date, defaults to 1/1/2009  		  	   		   	 		  		  		    	 		 		   		 		  
        :type ed: datetime  		  	   		   	 		  		  		    	 		 		   		 		  
        :param sv: The starting value of the portfolio  		  	   		   	 		  		  		    	 		 		   		 		  
        :type sv: int  		  	   		   	 		  		  		    	 		 		   		 		  
        :return: A DataFrame with values representing trades for each day. Legal values are +1000.0 indicating  		  	   		   	 		  		  		    	 		 		   		 		  
            a BUY of 1000 shares, -1000.0 indicating a SELL of 1000 shares, and 0.0 indicating NOTHING.  		  	   		   	 		  		  		    	 		 		   		 		  
            Values of +2000 and -2000 for trades are also legal when switching from long to short or short to  		  	   		   	 		  		  		    	 		 		   		 		  
            long so long as net holdings are constrained to -1000, 0, and 1000.  		  	   		   	 		  		  		    	 		 		   		 		  
        :rtype: pandas.DataFrame  		  	   		   	 		  		  		    	 		 		   		 		  
        """  		  	   		   	 		  		  		    	 		 		   		 		  
  		  	   		   	 		  		  		    	 		 		   		 		  
        # here we build a fake set of trades  		  	   		   	 		  		  		    	 		 		   		 		  
        # your code should return the same sort of data  		  	   		   	 		  		  		    	 		 		   		 		  
        start_date = sd
        end_date = ed
        symbols = [symbol]

        df = ut.get_data(symbols, pd.date_range(start_date, end_date))
        df = df.drop('SPY', 1)
        x_test = pd.DataFrame()
        y_test = pd.DataFrame()
        order = []
        shares = []
        hold = 0
        flag = 0
        data = pd.DataFrame()
        df_trades = df.copy()
        df_trades[symbols] = 0
        for j in df.columns.values:
            price_sma, bbp, momentum = indicators.indicators(df[j])
            data['price_sma'] = price_sma
            data['bbp'] = bbp
            data['momentum'] = momentum
            # data.fillna(0, inplace=True)
            data.fillna(method='ffill', inplace=True)
            data.fillna(method='bfill', inplace=True)
            data = np.array(data)

            x_test = data[:, 0:2]
            y_test = self.learner.query(x_test)
            # print(y_test)
            for i in range(len(df.index)):
                if hold == 0:
                    if y_test[i] > 0:
                        df_trades[j][i] = 1000
                        order.append('BUY')
                        shares.append(1000)
                        hold = 1000
                    elif y_test[i] < 0:
                        df_trades[j][i] = -1000
                        order.append('SELL')
                        shares.append(1000)
                        hold = -1000
                    else:
                        df_trades[j][i] = 0
                        order.append('Na')
                        shares.append(0)
                        hold = 0
                elif hold == 1000:
                    if y_test[i] < 0:
                        df_trades[j][i] = -2000
                        order.append('SELL')
                        shares.append(2000)
                        hold = -1000
                    else:
                        df_trades[j][i] = 0
                        order.append('Na')
                        shares.append(0)
                        hold = 1000
                elif hold == -1000:
                    if y_test[i] > 0:
                        df_trades[j][i] = 2000
                        order.append('BUY')
                        shares.append(2000)
                        hold = 1000
                    else:
                        df_trades[j][i] = 0
                        order.append('Na')
                        shares.append(0)
                        hold = -1000

        # print(len(order))
        # print(len(df_trades.index))
        df_trades['Order'] = order
        df_trades['Shares'] = shares
        trades = df_trades.copy()
        # print(trades)
        #
        # dates = pd.date_range(sd, ed)
        # prices_all = ut.get_data([symbol], dates)  # automatically adds SPY
        # trades = prices_all[[symbol,]]  # only portfolio symbols
        # trades_SPY = prices_all["SPY"]  # only SPY, for comparison later
        # trades.values[:, :] = 0  # set them all to nothing
        # trades.values[0, :] = 1000  # add a BUY at the start
        # trades.values[40, :] = -1000  # add a SELL
        # trades.values[41, :] = 1000  # add a BUY
        # trades.values[60, :] = -2000  # go short from long
        # trades.values[61, :] = 2000  # go long from short
        # trades.values[-1, :] = -1000  # exit on the last day
        if self.verbose:  		  	   		   	 		  		  		    	 		 		   		 		  
            print(type(trades))  # it better be a DataFrame!  		  	   		   	 		  		  		    	 		 		   		 		  
        if self.verbose:  		  	   		   	 		  		  		    	 		 		   		 		  
            print(trades)  		  	   		   	 		  		  		    	 		 		   		 		  
        if self.verbose:  		  	   		   	 		  		  		    	 		 		   		 		  
            print(prices_all)
        df = pd.DataFrame(df_trades.iloc[:, 0])
        return df

    def testPolicy1(
            self,
            symbol="IBM",
            sd=dt.datetime(2009, 1, 1),
            ed=dt.datetime(2010, 1, 1),
            sv=10000,
    ):
        """
        Tests your learner using data outside of the training data

        :param symbol: The stock symbol that you trained on on
        :type symbol: str
        :param sd: A datetime object that represents the start date, defaults to 1/1/2008
        :type sd: datetime
        :param ed: A datetime object that represents the end date, defaults to 1/1/2009
        :type ed: datetime
        :param sv: The starting value of the portfolio
        :type sv: int
        :return: A DataFrame with values representing trades for each day. Legal values are +1000.0 indicating
            a BUY of 1000 shares, -1000.0 indicating a SELL of 1000 shares, and 0.0 indicating NOTHING.
            Values of +2000 and -2000 for trades are also legal when switching from long to short or short to
            long so long as net holdings are constrained to -1000, 0, and 1000.
        :rtype: pandas.DataFrame
        """

        # here we build a fake set of trades
        # your code should return the same sort of data
        start_date = sd
        end_date = ed
        symbols = [symbol]

        df = ut.get_data(symbols, pd.date_range(start_date, end_date))
        df = df.drop('SPY', 1)
        x_test = pd.DataFrame()
        y_test = pd.DataFrame()
        order = []
        shares = []
        hold = 0
        flag = 0
        data = pd.DataFrame()
        df_trades = df.copy()
        df_trades[symbols] = 0
        for j in df.columns.values:
            price_sma, bbp, momentum = indicators.indicators(df[j])
            data['price_sma'] = price_sma
            data['bbp'] = bbp
            data['momentum'] = momentum
            # data.fillna(0, inplace=True)
            data.fillna(method='ffill', inplace=True)
            data.fillna(method='bfill', inplace=True)
            data = np.array(data)

            x_test = data[:, 0:2]
            y_test = self.learner.query(x_test)
            # print(y_test)
            for i in range(len(df.index)):
                if hold == 0:
                    if y_test[i] > 0:
                        df_trades[j][i] = 1000
                        order.append('BUY')
                        shares.append(1000)
                        hold = 1000
                    elif y_test[i] < 0:
                        df_trades[j][i] = -1000
                        order.append('SELL')
                        shares.append(1000)
                        hold = -1000
                    else:
                        df_trades[j][i] = 0
                        order.append('Na')
                        shares.append(0)
                        hold = 0
                elif hold == 1000:
                    if y_test[i] < 0:
                        df_trades[j][i] = -2000
                        order.append('SELL')
                        shares.append(2000)
                        hold = -1000
                    else:
                        df_trades[j][i] = 0
                        order.append('Na')
                        shares.append(0)
                        hold = 1000
                elif hold == -1000:
                    if y_test[i] > 0:
                        df_trades[j][i] = 2000
                        order.append('BUY')
                        shares.append(2000)
                        hold = 1000
                    else:
                        df_trades[j][i] = 0
                        order.append('Na')
                        shares.append(0)
                        hold = -1000

        # print(len(order))
        # print(len(df_trades.index))
        df_trades['Order'] = order
        df_trades['Shares'] = shares
        trades = df_trades.copy()
        # print(trades)
        #
        # dates = pd.date_range(sd, ed)
        # prices_all = ut.get_data([symbol], dates)  # automatically adds SPY
        # trades = prices_all[[symbol,]]  # only portfolio symbols
        # trades_SPY = prices_all["SPY"]  # only SPY, for comparison later
        # trades.values[:, :] = 0  # set them all to nothing
        # trades.values[0, :] = 1000  # add a BUY at the start
        # trades.values[40, :] = -1000  # add a SELL
        # trades.values[41, :] = 1000  # add a BUY
        # trades.values[60, :] = -2000  # go short from long
        # trades.values[61, :] = 2000  # go long from short
        # trades.values[-1, :] = -1000  # exit on the last day
        if self.verbose:
            print(type(trades))  # it better be a DataFrame!
        if self.verbose:
            print(trades)
        if self.verbose:
            print(prices_all)
        return trades
    def author(self):
        return 'lzhao340'
  		  	   		   	 		  		  		    	 		 		   		 		  
if __name__ == "__main__":  		  	   		   	 		  		  		    	 		 		   		 		  
    print("One does not simply think up a strategy")
    learner = StrategyLearner(verbose=False,impact=0,commission=0)
    learner.add_evidence(
        symbol="JPM",
        sd=dt.datetime(2008, 1, 1),
        ed=dt.datetime(2009, 1, 1),
        sv=10000,
    )
    df = learner.testPolicy1(symbol="JPM",
        sd=dt.datetime(2008, 1, 1),
        ed=dt.datetime(2009, 1, 1),
        sv=10000,)
    print(df)