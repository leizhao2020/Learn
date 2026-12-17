ManualStrategy.py
    Code implementing a ManualStrategy
    To run: PYTHONPATH=../:. python ManualStrategy.py
    import ManualStrategy as ms
    df_trades = ms.testPolicy(symbol = "JPM", sd=dt.datetime(2008, 1, 1), ed=dt.datetime(2009,12,31), sv = 100000)
StrategyLearner.py
    Code implementing a StrategyLearner
    To run: PYTHONPATH=../:. python StrategyLearner.py
    import StrategyLearner as sl
    learner = sl.StrategyLearner(verbose=False, commission=9.95, impact=0.005)
    learner.add_evidence(symbol="JPM", sd=dt.datetime(2008, 1, 1), ed=dt.datetime(2009, 12, 31), sv=100000)
    df_trades = learner.testPolicy(symbol="JPM", sd=dt.datetime(2010, 1, 1), ed=dt.datetime(2011, 12, 31), sv=100000)
BagLearner.py
    Code a BagLearner containing Random Trees
    To run: PYTHONPATH=../:. python BagLearner.py
    import BagLearner as bl
    learner = bl.BagLearner(kwargs = {'leaf_size' : 15}, bags = 20, boost = False, verbose=False)
    learner.add_evidence(x_train, y_train)
    y_predict = learner.query(x_test)
marketsimcode.py
    Modified Code to calculate Portfolio Value
    To run: PYTHONPATH=../:. python maketsimcode.py
    import marketisimcode
    marketsim.compute_portvals(orders_file=df1,start_val=100000,commission=9.95,impact=0.005)
indicators.py
    Code implementing indicators, also generate the charts that illustrate indicators
    To run: PYTHONPATH=../:. python indicators.py
    import indicators
    indicators.indicators(symbol = "JPM", sd=dt.datetime(2008, 1, 1), ed=dt.datetime(2009,12,31), sv = 100000)
Experiment1.py
    Code performing Experiment1
    To run: PYTHONPATH=../:. python Experiment1.py
    import Experiment1
    Experiment1.experiment1()
Experiment2.py
    Code performing Experiment2
    To run: PYTHONPATH=../:. python Experiment2.py
    import Experiment2
    Experiment1.experiment2()
testproject.py
    Code implementing entry point to the project
    To run: PYTHONPATH=../:. python testproject.py