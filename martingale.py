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
  		  	   		 		  			  		 			     			  	 
Student Name: Eric Feirouz (replace with your name)  		  	   		 		  			  		 			     			  	 
GT User ID: efeirouz3 (replace with your User ID)  		  	   		 		  			  		 			     			  	 
TODO: GT ID: 903739509 (replace with your GT ID)  		  	   		 		  			  		 			     			  	 
"""  		  	   		 		  			  		 			     			  	 
  		  	   		 		  			  		 			     			  	 
import numpy as np

import matplotlib.pyplot as plt

  		  	   		 		  			  		 			     			  	 
  		  	   		 		  			  		 			     			  	 
def author():  		  	   		 		  			  		 			     			  	 
    """  		  	   		 		  			  		 			     			  	 
    :return: The GT username of the student  		  	   		 		  			  		 			     			  	 
    :rtype: str  		  	   		 		  			  		 			     			  	 
    """  		  	   		 		  			  		 			     			  	 
    return "efeirouz3"  # replace tb34 with your Georgia Tech username.

def study_group():
    return "efeirouz3"
  		  	   		 		  			  		 			     			  	 
def gtid():  		  	   		 		  			  		 			     			  	 
    """  		  	   		 		  			  		 			     			  	 
    :return: The GT ID of the student  		  	   		 		  			  		 			     			  	 
    :rtype: int  		  	   		 		  			  		 			     			  	 
    """  		  	   		 		  			  		 			     			  	 
    return 903739509
  		  	   		 		  			  		 			     			  	 
  		  	   		 		  			  		 			     			  	 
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

"""
episode_winnings = $0
while episode_winnings < $80:
    won = False
    bet_amount = $1
    while not won
        wager bet_amount on black
        won = result of roulette wheel spin
        if won == True:
            episode_winnings = episode_winnings + bet_amount
        else:
            episode_winnings = episode_winnings - bet_amount
            bet_amount = bet_amount * 2
"""
def run_episode(win_prob_of_game):
    winnings = np.zeros(1001)
    episode_winnings = 0
    spins = 0
    while episode_winnings < 80 and spins < 1000:
        won = False
        bet_amount = 1
        while not won and spins < 1000:
            won = get_spin_result(win_prob_of_game)
            spins = spins + 1
            if won:
                episode_winnings = episode_winnings + bet_amount
            else:
                episode_winnings = episode_winnings - bet_amount
                bet_amount = bet_amount * 2
            winnings[spins] = episode_winnings
    if spins < 1000:
        winnings[spins+1:] = episode_winnings


    return winnings


def run_episode_with_bankroll(win_prob_of_game):
    winnings = np.zeros(1001)
    lower_limit = -256
    episode_winnings = 0
    spins = 0
    while lower_limit < episode_winnings < 80 and spins < 1000:
        won = False
        bet_amount = 1
        while not won and spins < 1000 and lower_limit < episode_winnings < 80:
            bankroll_remaining = abs(lower_limit) + episode_winnings
            bet_amount = min(bet_amount, bankroll_remaining)
            if bet_amount <= 0: break
            won = get_spin_result(win_prob_of_game)
            spins = spins + 1
            if won:
                episode_winnings = episode_winnings + bet_amount
            else:
                episode_winnings = episode_winnings - bet_amount
                bet_amount = bet_amount * 2

            winnings[spins] = episode_winnings
    if spins < 1000:
        winnings[spins+1:] = episode_winnings


    return winnings

  		  	   		 		  			  		 			     			  	 
  		  	   		 		  			  		 			     			  	 
def test_code():  		  	   		 		  			  		 			     			  	 
    """  		  	   		 		  			  		 			     			  	 
    Method to test your code  		  	   		 		  			  		 			     			  	 
    """  		  	   		 		  			  		 			     			  	 
    win_prob = 18/38  # set appropriately to the probability of a win
    np.random.seed(gtid()) # do this only once

    np10 = np.zeros((10,1001))
    for i in range(10):
        np10[i] = run_episode(win_prob)
        plt.plot(np10[i], label="Episode" + str(i+1))
    plt.title("10 Episode Results")
    plt.xlim(0,300)
    plt.xlabel("Spins($)")
    plt.ylim(-256,100)
    plt.ylabel("Winnings")
    plt.legend()
    plt.savefig("Figure1.png")
    plt.close()


    np1000 = np.zeros((1000,1001))
    for i in range(1000):
        np1000[i] = run_episode(win_prob)

    """
    Final winnings calculations for question 1.1
    """

    final_winnings= np1000[:, -1]

    print("Experiment 1 Probability " + str(np.mean(final_winnings >= 80)))

    print("Experiment 1 Expected Value " + str(np.mean(final_winnings)))

    meanArr = np.mean(np1000,0)
    stdArr = np.std(np1000,0)
    plt.plot(meanArr, label="Mean")
    plt.plot(meanArr - stdArr, label="Mean - Standard Deviation")
    plt.plot(meanArr + stdArr, label="Mean + Standard Deviation")
    plt.title("1000 Episode Mean")
    plt.xlim(0,300)
    plt.xlabel("Spins")
    plt.ylim(-256,100)
    plt.ylabel("Winnings($)")
    plt.legend()
    plt.savefig("Figure2.png")
    plt.close()


    medianArr = np.median(np1000,0)
    plt.plot(medianArr, label="Median")
    plt.plot(medianArr - stdArr, label="Median - Standard Deviati.on")
    plt.plot(medianArr + stdArr, label="Median + Standard Deviation")
    plt.title("1000 Episode Median")
    plt.xlim(0,300)
    plt.xlabel("Spins")
    plt.ylim(-256,100)
    plt.ylabel("Winnings($)")
    plt.legend()
    plt.savefig("Figure3.png")
    plt.close()


    npBankrolled = np.zeros((1000,1001))

    for i in range(1000):
        npBankrolled[i] = run_episode_with_bankroll(win_prob)

    """
    Final winnings calculations for question 1.4
    """

    final_winnings = npBankrolled[:, -1]

    print(np.sum(final_winnings >=0));

    print("Experiment 2 probability "  + str(np.mean(final_winnings >= 80)))
    print("Experiment 2 Expected Value " + str(np.mean(final_winnings)))

    meanArr = np.mean(npBankrolled,0)
    stdArr = np.std(npBankrolled,0)

    plt.plot(meanArr, label="Mean")
    plt.plot(meanArr - stdArr, label="Mean - Standard Deviation")
    plt.plot(meanArr + stdArr, label="Mean + Standard Deviation")
    plt.title("Bankrolled Mean")
    plt.xlim(0,300)
    plt.xlabel("Spins")
    plt.ylim(-256,100)
    plt.ylabel("Winnings($)")
    plt.legend()
    plt.savefig("Figure4.png")
    plt.close()


    medianArr = np.median(npBankrolled,0)
    plt.plot(medianArr, label="Median")
    plt.plot(medianArr - stdArr, label="Median - Standard Deviation")
    plt.plot(medianArr + stdArr, label="Median + Standard Deviation")
    plt.title("Bankrolled Median")
    plt.xlim(0,300)
    plt.xlabel("Spins")
    plt.ylim(-256,100)
    plt.ylabel("Winnings($)")
    plt.legend()
    plt.savefig("Figure5.png")
    plt.close()





  		  	   		 		  			  		 			     			  	 
if __name__ == "__main__":  		  	   		 		  			  		 			     			  	 
    test_code()  		  	   		 		  			  		 			     			  	 
