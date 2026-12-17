import numpy as np

class DTLearner(object):

    def __init__(self, leaf_size=1, verbose=False):

        self.leaf_size = leaf_size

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

        y = data_y.reshape((data_y.shape[0],1))
        data = np.append(data_x, y, axis=1)

        self.tree = self.build_tree(data)



    def find_best_split(self, data):
        split_i = 0
        max_coef = 0
        x = data[:, :-1]
        y = data[:, -1]
        column_num = x.shape[1]
        for k in range(column_num):
            coef = np.corrcoef(x[:, k], y)
            coef = np.absolute(coef[0, 1])

            if coef > max_coef:
                max_coef = coef
                split_i = k

        return split_i

    def build_tree(self, data):
        if data.shape[0] <= self.leaf_size:
            return np.array([['leaf', np.mean(data[:,-1]), None, None]])
        elif np.all(data[:, -1] == data[0, -1], axis=0):
            return np.array([['leaf', data[0, -1], None, None]])
        else:
            i = self.find_best_split(data)

            splitval = np.median(data[:, i], axis=0)
            max_val = np.max(data[:, i], axis=0)
            if splitval == max_val:
                return np.array([['leaf', np.mean(data[:,-1]), None, None]])

            lefttree = self.build_tree(data[data[:, i] <= splitval])
            righttree = self.build_tree(data[data[:, i] > splitval])

            root = np.array([[i, splitval, 1, lefttree.shape[0]+1]])
            temp = np.append(root, lefttree, axis=0)
            return np.append(temp, righttree, axis=0)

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

        row_num = points.shape[0]
        for k in range(row_num):
            value = self.query_tree(points[k,:])
            result.append(float(value))
        return result

    def query_tree(self, points):
        node = 0
        while (self.tree[node, 0] != 'leaf'):
            factor = self.tree[node, 0]
            splitval = self.tree[node, 1]

            if points[int(factor)] <= float(splitval):
                node = node + int(self.tree[node, 2])
            else:
                node = node + int(self.tree[node, 3])

        return self.tree[node, 1]

if __name__ == "__main__":
    print("the secret clue is 'zzyzx'")