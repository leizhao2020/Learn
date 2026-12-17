import numpy as np
import BagLearner as bl
import LinRegLearner as lr

class InsaneLearner(object):

    def __init__(self, learner = bl.BagLearner, kwargs = {'leaf_size' : 1}, bags = 20, boost = False, verbose=False):
        self.learner = learner
        self.kwargs = kwargs
        self.bags = bags
        self.boost = boost
        self.verbose = verbose
        self.learner_list = []
        for k in range(20):
            self.learner_list.append(bl.BagLearner(learner=lr.LinRegLearner, kwargs={}, bags=20, boost=False, verbose=False))
        pass

    def author(self):
        """
        :return: The GT username of the student
        :rtype: str
        """
        return "lzhao340"

    def add_evidence(self, data_x, data_y):
        """
        Add training data to learner

        :param data_x: A set of feature values used to train the learner
        :type data_x: numpy.ndarray
        :param data_y: The value we are attempting to predict given the X data
        :type data_y: numpy.ndarray
        """

        for k in range(20):
            self.learner_list[k].add_evidence(data_x,data_y)


    def query(self, points):
        """
        Estimate a set of test points given the model we built.

        :param points: A numpy array with each row corresponding to a specific query.
        :type points: numpy.ndarray
        :return: The predicted result of the input data according to the trained model
        :rtype: numpy.ndarray
        """
        # return (self.model_coefs[:-1] * points).sum(axis=1) + self.model_coefs[
        #     -1
        # ]
        result = []
        for k in range(20):
            result.append(self.learner_list[k].query(points))
        result = np.array(result)
        pred_result = np.mean(result,axis=0)
        return pred_result



if __name__ == "__main__":
    print("the secret clue is 'zzyzx'")