""""""  		  	   		   	 		  		  		    	 		 		   		 		  
"""Assess a betting strategy.  		  	   		   	 		  		  		    	 		 		   		 		  
  		  	   		   	 		  		  		    	 		 		   		 		  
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
  		  	   		   	 		  		  		    	 		 		   		 		  
Student Name: Lei Zhao (replace with your name)  		  	   		   	 		  		  		    	 		 		   		 		  
GT User ID: lzhao340 (replace with your User ID)  		  	   		   	 		  		  		    	 		 		   		 		  
GT ID: 903657084 (replace with your GT ID)  		  	   		   	 		  		  		    	 		 		   		 		  
"""  		  	   		   	 		  		  		    	 		 		   		 		  
  		  	   		   	 		  		  		    	 		 		   		 		  
import numpy as np  		  	   		   	 		  		  		    	 		 		   		 		  
import matplotlib.pyplot as plt
  		  	   		   	 		  		  		    	 		 		   		 		  
def author():  		  	   		   	 		  		  		    	 		 		   		 		  
    """  		  	   		   	 		  		  		    	 		 		   		 		  
    :return: The GT username of the student  		  	   		   	 		  		  		    	 		 		   		 		  
    :rtype: str  		  	   		   	 		  		  		    	 		 		   		 		  
    """  		  	   		   	 		  		  		    	 		 		   		 		  
    return "lzhao340"  # replace tb34 with your Georgia Tech username.
  		  	   		   	 		  		  		    	 		 		   		 		  
  		  	   		   	 		  		  		    	 		 		   		 		  
def gtid():  		  	   		   	 		  		  		    	 		 		   		 		  
    """  		  	   		   	 		  		  		    	 		 		   		 		  
    :return: The GT ID of the student  		  	   		   	 		  		  		    	 		 		   		 		  
    :rtype: int  		  	   		   	 		  		  		    	 		 		   		 		  
    """  		  	   		   	 		  		  		    	 		 		   		 		  
    return 903657084  # replace with your GT ID number
  		  	   		   	 		  		  		    	 		 		   		 		  
  		  	   		   	 		  		  		    	 		 		   		 		  
def get_spin_result(win_prob):  		  	   		   	 		  		  		    	 		 		   		 		  
    """  		  	   		   	 		  		  		    	 		 		   		 		  
    Given a win probability between 0 and 1, the function returns whether the probability will result in a win.  		  	   		   	 		  		  		    	 		 		   		 		  
  		  	   		   	 		  		  		    	 		 		   		 		  
    :param win_prob: The probability of winning  		  	   		   	 		  		  		    	 		 		   		 		  
    :type win_prob: float  		  	   		   	 		  		  		    	 		 		   		 		  
    :return: The result of the spin.  		  	   		   	 		  		  		    	 		 		   		 		  
    :rtype: bool  		  	   		   	 		  		  		    	 		 		   		 		  
    """  		  	   		   	 		  		  		    	 		 		   		 		  
    result = False  		  	   		   	 		  		  		    	 		 		   		 		  
    if np.random.random() <= win_prob:  		  	   		   	 		  		  		    	 		 		   		 		  
        result = True  		  	   		   	 		  		  		    	 		 		   		 		  
    return result  		  	   		   	 		  		  		    	 		 		   		 		  


def test_code():  		  	   		   	 		  		  		    	 		 		   		 		  
    """  		  	   		   	 		  		  		    	 		 		   		 		  
    Method to test your code  		  	   		   	 		  		  		    	 		 		   		 		  
    """  		  	   		   	 		  		  		    	 		 		   		 		  
    win_prob = (18/38)  # set appropriately to the probability of a win
    np.random.seed(gtid())  # do this only once  		  	   		   	 		  		  		    	 		 		   		 		  
    print(get_spin_result(win_prob))  # test the roulette spin  		  	   		   	 		  		  		    	 		 		   		 		  
    # add your code here to implement the experiments  		  	   		   	 		  		  		    	 		 		   		 		  

  	### Figure1
    episodes = 10
    for episode in range(episodes):
        winning = np.full((1000), 80)
        winning[0] = 0
        episode_winnings = 0
        bet_amount = 1
        for i in range(1, 1000):
            if episode_winnings < 80:
                won = get_spin_result(win_prob)
                if won:
                    episode_winnings = episode_winnings + bet_amount
                    bet_amount = 1
                else:
                    episode_winnings = episode_winnings - bet_amount
                    bet_amount = bet_amount * 2
                winning[i] = episode_winnings

        # print(winning)
        plt.plot(winning)

    plt.xlim([0, 300])
    plt.ylim([-256, 100])
    plt.title("Figure1")
    plt.xlabel("Bet")
    plt.ylabel("Winning")
    plt.legend(['episode 1', 'episode 2', 'episode 3', 'episode 4', 'episode 5', 'episode 6', 'episode 7', 'episode 8', 'episode 9',
                'episode 10'])
    plt.savefig('Figure1.png')
    plt.clf()

    ### Figure2 and Figure3
    episodes = 1000
    winning = np.full((1000, 1000), 80)

    for episode in range(episodes):
        winning[episode, 0] = 0
        episode_winnings = 0
        bet_amount = 1
        for i in range(1, 1000):
            if episode_winnings < 80:
                won = get_spin_result(win_prob)
                if won:
                    episode_winnings = episode_winnings + bet_amount
                    bet_amount = 1
                else:
                    episode_winnings = episode_winnings - bet_amount
                    bet_amount = bet_amount * 2
                winning[episode, i] = episode_winnings
    mean_winning = winning.mean(axis=0)
    std_winning = winning.std(axis=0)
    mean_up = mean_winning + std_winning
    mean_low = mean_winning - std_winning

    median_winning = np.median(winning, axis=0)
    median_up = median_winning + std_winning
    median_low = median_winning - std_winning

    plt.plot(mean_winning)
    plt.plot(mean_up)
    plt.plot(mean_low)
    plt.xlim([0, 300])
    plt.ylim([-256, 100])
    plt.title("Figure2")
    plt.xlabel("Bet")
    plt.ylabel("Winning")
    plt.legend(['Mean', 'Mean+std', 'Mean-std'])
    plt.savefig('Figure2.png')
    plt.clf()

    plt.plot(median_winning)
    plt.plot(median_up)
    plt.plot(median_low)
    plt.xlim([0, 300])
    plt.ylim([-256, 100])
    plt.title("Figure3")
    plt.xlabel("Bet")
    plt.ylabel("Winning")
    plt.legend(['Median', 'Median+std', 'Median-std'])
    plt.savefig('Figure3.png')
    plt.clf()

    ### Figure4 and Figure5
    episodes = 1000
    winning = np.full((1000, 1000), 80)
    for episode in range(episodes):
        winning[episode, 0] = 0
        episode_winnings = 0
        bet_amount = 1
        for i in range(1, 1000):
            if episode_winnings < 80 and episode_winnings > -256:
                won = get_spin_result(win_prob)
                if won:
                    episode_winnings = episode_winnings + bet_amount
                    bet_amount = 1
                else:
                    episode_winnings = episode_winnings - bet_amount

                    if (256 + episode_winnings) <= 0:
                        winning[episode, i:] = -256
                        break
                    if 0 < (256 + episode_winnings) < (bet_amount * 2):
                        bet_amount = 256 + episode_winnings
                    else:
                        bet_amount = bet_amount * 2
                winning[episode, i] = episode_winnings

        # plt.plot(winning)
    mean_winning = winning.mean(axis=0)
    std_winning = winning.std(axis=0)
    mean_up = mean_winning + std_winning
    mean_low = mean_winning - std_winning

    median_winning = np.median(winning, axis=0)
    median_up = median_winning + std_winning
    median_low = median_winning - std_winning

    plt.plot(mean_winning)
    plt.plot(mean_up)
    plt.plot(mean_low)
    plt.xlim([0, 300])
    plt.ylim([-256, 100])
    plt.title("Figure4")
    plt.xlabel("Bet")
    plt.ylabel("Winning")
    plt.legend(['Mean', 'Mean+std', 'Mean-std'])
    plt.savefig('Figure4.png')
    plt.clf()

    plt.plot(median_winning)
    plt.plot(median_up)
    plt.plot(median_low)
    plt.xlim([0, 300])
    plt.ylim([-256, 100])
    plt.title("Figure5")
    plt.xlabel("Bet")
    plt.ylabel("Winning")
    plt.legend(['Median', 'Median+std', 'Median-std'])
    plt.savefig('Figure5.png')
    plt.clf()


if __name__ == "__main__":  		  	   		   	 		  		  		    	 		 		   		 		  
    test_code()  		  	   		   	 		  		  		    	 		 		   		 		  
