""""""  		  	   		   	 		  		  		    	 		 		   		 		  
"""  		  	   		   	 		  		  		    	 		 		   		 		  
Test a learner.  (c) 2015 Tucker Balch  		  	   		   	 		  		  		    	 		 		   		 		  
  		  	   		   	 		  		  		    	 		 		   		 		  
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
"""  		  	   		   	 		  		  		    	 		 		   		 		  
  		  	   		   	 		  		  		    	 		 		   		 		  
import math  		  	   		   	 		  		  		    	 		 		   		 		  
import sys  		  	   		   	 		  		  		    	 		 		   		 		  
  		  	   		   	 		  		  		    	 		 		   		 		  
import numpy as np
import matplotlib.pyplot as plt
  		  	   		   	 		  		  		    	 		 		   		 		  
import LinRegLearner as lrl
import DTLearner as dt
import RTLearner as rt
import BagLearner as bl
import InsaneLearner as it
  		  	   		   	 		  		  		    	 		 		   		 		  
if __name__ == "__main__":  		  	   		   	 		  		  		    	 		 		   		 		  
    if len(sys.argv) != 2:  		  	   		   	 		  		  		    	 		 		   		 		  
        print("Usage: python testlearner.py <filename>")  		  	   		   	 		  		  		    	 		 		   		 		  
        sys.exit(1)
    if sys.argv[1] == "Data/Istanbul.csv":
        inf = open(sys.argv[1])
        data = np.genfromtxt(inf, delimiter=',')
        data = data[1:, 1:]
    else:
        inf = open(sys.argv[1])
        data = np.array(list([map(float, s.strip().split(',')) for s in inf.readlines()]))


    # compute how much of the data is training and testing  		  	   		   	 		  		  		    	 		 		   		 		  
    train_rows = int(0.6 * data.shape[0])  		  	   		   	 		  		  		    	 		 		   		 		  
    test_rows = data.shape[0] - train_rows  		  	   		   	 		  		  		    	 		 		   		 		  
  		  	   		   	 		  		  		    	 		 		   		 		  
    # separate out training and testing data  		  	   		   	 		  		  		    	 		 		   		 		  
    train_x = data[:train_rows, 0:-1]  		  	   		   	 		  		  		    	 		 		   		 		  
    train_y = data[:train_rows, -1]  		  	   		   	 		  		  		    	 		 		   		 		  
    test_x = data[train_rows:, 0:-1]  		  	   		   	 		  		  		    	 		 		   		 		  
    test_y = data[train_rows:, -1]  		  	   		   	 		  		  		    	 		 		   		 		  
  		  	   		   	 		  		  		    	 		 		   		 		  
    print(f"{test_x.shape}")
    print(f"{test_y.shape}")

    # create a learner and train it
    learner = lrl.LinRegLearner(verbose=True)  # create a LinRegLearner
    learner.add_evidence(train_x, train_y)  # train it
    print(learner.author())

    # evaluate in sample
    pred_y = learner.query(train_x)  # get the predictions
    rmse = math.sqrt(((train_y - pred_y) ** 2).sum() / train_y.shape[0])
    print()
    print("In sample results")
    print(f"RMSE: {rmse}")
    c = np.corrcoef(pred_y, y=train_y)
    print(f"corr: {c[0,1]}")

    # evaluate out of sample
    pred_y = learner.query(test_x)  # get the predictions
    rmse = math.sqrt(((test_y - pred_y) ** 2).sum() / test_y.shape[0])
    print()
    print("Out of sample results")
    print(f"RMSE: {rmse}")
    c = np.corrcoef(pred_y, y=test_y)
    print(f"corr: {c[0,1]}")

    # Experiment-1
    learner = dt.DTLearner(verbose=True)
    print(learner.author())
    rmse_train = []
    rmse_test = []
    for i in range(1, 51):
        learner = dt.DTLearner(leaf_size=i, verbose=True)
        learner.add_evidence(train_x, train_y)
        pred_train = learner.query(train_x)
        rmse1 = math.sqrt(((train_y - pred_train) ** 2).sum() / train_y.shape[0])
        rmse_train.append(rmse1)
        pred_test = learner.query(test_x)
        rmse2 = math.sqrt(((test_y - pred_test) ** 2).sum() / test_y.shape[0])
        rmse_test.append(rmse2)

    plt.plot(rmse_train)
    plt.plot(rmse_test)
    plt.title("Leaf size Vs. RMSE in DTLearner")
    plt.xlabel("Leaf size")
    plt.ylabel("RMSE")
    plt.legend(['In sample', 'Out of sample'])
    plt.savefig('Figure1.png')
    plt.clf()

    # Experiment-2
    learner = dt.DTLearner(verbose=True)
    print(learner.author())
    rmse_train = []
    rmse_test = []
    for i in range(1, 51):
        learner = bl.BagLearner(learner=dt.DTLearner, kwargs={"leaf_size": i}, bags=20, boost=False, verbose=False)
        learner.add_evidence(train_x, train_y)
        pred_train = learner.query(train_x)
        rmse1 = math.sqrt(((train_y - pred_train) ** 2).sum() / train_y.shape[0])
        rmse_train.append(rmse1)
        pred_test = learner.query(test_x)
        rmse2 = math.sqrt(((test_y - pred_test) ** 2).sum() / test_y.shape[0])
        rmse_test.append(rmse2)

    plt.plot(rmse_train)
    plt.plot(rmse_test)
    plt.title("Leaf size Vs. RMSE in Bagging DTLearner")
    plt.xlabel("Leaf size")
    plt.ylabel("RMSE")
    plt.legend(['In sample', 'Out of sample'])
    plt.savefig('Figure2.png')
    plt.clf()

    # Experiment-3 MAE
    print(learner.author())
    mae_dt = []
    mae_rt = []
    for i in range(1, 51):
        learner = dt.DTLearner(leaf_size=i, verbose=True)
        learner.add_evidence(train_x, train_y)
        pred_test = learner.query(test_x)

        mae = np.sum(np.absolute(pred_test - test_y)) / test_y.shape[0]

        mae_dt.append(mae)

    for i in range(1, 51):
        learner = rt.RTLearner(leaf_size=i, verbose=True)
        learner.add_evidence(train_x, train_y)
        pred_test = learner.query(test_x)

        mae = np.sum(np.absolute(pred_test - test_y)) / test_y.shape[0]

        mae_rt.append(mae)


    plt.plot(mae_dt)
    plt.plot(mae_rt)
    plt.title("DTLearner Vs. RTLearner using MAE")
    plt.xlabel("Leaf size")
    plt.ylabel("MAE")
    plt.legend(['DTLearner', 'RTLearner'])
    plt.savefig('Figure3-1.png')
    plt.clf()

    # Experiment-3 R-squared
    print(learner.author())
    r2_dt = []
    r2_rt = []
    for i in range(1, 51):
        learner = dt.DTLearner(leaf_size=i, verbose=True)
        learner.add_evidence(train_x, train_y)
        pred_test = learner.query(test_x)
        y_bar = np.mean(test_y)
        tss = np.sum((y_bar - test_y)**2)
        rss = np.sum((pred_test - test_y)**2)
        r2 = 1 - (rss/tss)

        r2_dt.append(r2)

    for i in range(1, 51):
        learner = rt.RTLearner(leaf_size=i, verbose=True)
        learner.add_evidence(train_x, train_y)
        pred_test = learner.query(test_x)
        y_bar = np.mean(test_y)
        tss = np.sum((y_bar - test_y) ** 2)
        rss = np.sum((pred_test - test_y) ** 2)
        r2 = 1 - (rss / tss)

        r2_rt.append(r2)

    plt.plot(r2_dt)
    plt.plot(r2_rt)
    plt.title("DTLearner Vs. RTLearner using R-squared")
    plt.xlabel("Leaf size")
    plt.ylabel("R-squared")
    plt.legend(['DTLearner', 'RTLearner'])
    plt.savefig('Figure3-2.png')
    plt.clf()