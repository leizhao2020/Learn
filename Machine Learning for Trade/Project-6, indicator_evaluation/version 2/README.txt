TheoreticallyOptimalStrategy.py
    Code implementing a TheoreticallyOptimalStrategy
    To run: PYTHONPATH=../:. python TheoreticallyOptimalStrategy.py
    import TheoreticallyOptimalStrategy as tos
    df_trades = tos.testPolicy(symbol = "JPM", sd=dt.datetime(2008, 1, 1), ed=dt.datetime(2009,12,31), sv = 100000)
marketsimcode.py
    Modified Code to calculate Portfolio Value
    To run: PYTHONPATH=../:. python maketsimcode.py
    import marketisimcode
    marketsim.compute_portvals(orders_file=df1,start_val=100000,commission=0,impact=0)
indicators.py
    Code implementing indicators, also generate the charts that illustrate indicators
    To run: PYTHONPATH=../:. python indicators.py
    import indicators
    indicators.indicators(symbol = "JPM", sd=dt.datetime(2008, 1, 1), ed=dt.datetime(2009,12,31), sv = 100000)
testproject.py
    Code implementing entry point to the project
    To run: PYTHONPATH=../:. python testproject.py