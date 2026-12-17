""" 			  		 			     			  	   		   	  			  	
Models Base.  (c) 2021 Georgia Tech

Copyright 2021, Georgia Institute of Technology (Georgia Tech)
Atlanta, Georgia 30332
All Rights Reserved

Template code for CS 7643 Deep Learning

Georgia Tech asserts copyright ownership of this template and all derivative
works, including solutions to the projects assigned in this course. Students
and other users of this template code are advised not to share it with others
or to make it available on publicly viewable websites including repositories
such as Github, Bitbucket, and Gitlab.  This copyright statement should
not be removed or edited.

Sharing solutions with current or future students of CS 7643 Deep Learning is
prohibited and subject to being investigated as a GT honor code violation.

-----do not edit anything above this line---
"""

# Do not use packages that are not in standard distribution of python
import numpy as np


class _baseNetwork:
    def __init__(self, input_size=28 * 28, num_classes=10):
        self.input_size = input_size
        self.num_classes = num_classes

        self.weights = dict()
        self.gradients = dict()

    def _weight_init(self):
        pass

    def forward(self):
        pass

    def softmax(self, scores):
        """
        Compute softmax scores given the raw output from the model

        :param scores: raw scores from the model (N, num_classes)
        :return:
            prob: softmax probabilities (N, num_classes)
        """
        prob = None
        #############################################################################
        # TODO:                                                                     #
        #    1) Calculate softmax scores of input images                            #
        #############################################################################
        # Numerically stable with large exponentials
        exps = np.exp(scores - np.max(scores))
        for i in range(len(scores)):
            exps[i] /= np.sum(exps[i])
        # prob = exps / np.sum(exps,axis=0)
        prob = exps
        

        # citation: https://stackoverflow.com/questions/34968722/how-to-implement-the-softmax-function-in-python
        # citation: https://towardsdatascience.com/softmax-regression-in-python-multi-class-classification-3cb560d90cb2

        #############################################################################
        #                              END OF YOUR CODE                             #
        #############################################################################

        return prob

    def softmax_dev(self, scores):
        prob = None
        exps = np.exp(scores - np.max(scores))
        prob = exps / np.sum(exps, axis=0) * (1 - exps / np.sum(exps, axis=0))
        return prob

    def one_hot(self, y):
     
        y_hot = np.zeros((len(y), 10))
        y_hot[np.arange(len(y)), y] = 1

        return y_hot
    
    # citation: https://towardsdatascience.com/softmax-regression-in-python-multi-class-classification-3cb560d90cb2

    def cross_entropy_loss(self, x_pred, y):
        """
        Compute Cross-Entropy Loss based on prediction of the network and labels
        :param x_pred: Probabilities from the model (N, num_classes)
        :param y: Labels of instances in the batch
        :return: The computed Cross-Entropy Loss
        """
        loss = None
        #############################################################################
        # TODO:                                                                     #
        #    1) Implement Cross-Entropy Loss                                        #
        #############################################################################
        # m = y.shape[0]
        # loss = -1.0/m*np.sum(y*np.log(x_pred)+(1.0-y)*np.log(1.0-x_pred))
        # citation: https://github.com/michelucci/Logistic-Regression-Explained/blob/master/MNIST%20with%20Logistic%20Regression%20from%20scratch.ipynb
        # log_likelihood = -np.log(x_pred[range(m),y])
        # loss = np.sum(log_likelihood) / m
        # citation: https://deepnotes.io/softmax-crossentropy#cross-entropy-loss
        loss = -np.mean(np.log(x_pred[np.arange(len(y)), y]))
        #############################################################################
        #                              END OF YOUR CODE                             #
        #############################################################################
        return loss

    def compute_accuracy(self, x_pred, y):
        """
        Compute the accuracy of current batch
        :param x_pred: Probabilities from the model (N, num_classes)
        :param y: Labels of instances in the batch
        :return: The accuracy of the batch
        """
        acc = None
        #############################################################################
        # TODO:                                                                     #
        #    1) Implement the accuracy function                                     #
        #############################################################################
        # acc = np.sum(y==x_pred)/len(y)
        
        acc = np.mean(np.argmax(x_pred)==y)
        return acc

        #############################################################################
        #                              END OF YOUR CODE                             #
        #############################################################################
        

    def sigmoid(self, X):
        """
        Compute the sigmoid activation for the input

        :param X: the input data coming out from one layer of the model (N, layer size)
        :return:
            out: the value after the sigmoid activation is applied to the input (N, layer size)
        """
        out = None
        #############################################################################
        # TODO: Comput the sigmoid activation on the input                          #
        #############################################################################
        out = 1/(1 + np.exp(-X))
        #############################################################################
        #                              END OF YOUR CODE                             #
        #############################################################################
        return out

    def sigmoid_dev(self, x):
        """
        The analytical derivative of sigmoid function at x
        :param x: Input data
        :return: The derivative of sigmoid function at x
        """
        ds = None
        #############################################################################
        # TODO:                                                                     #
        #    1) Implement the derivative of Sigmoid function                        #
        #############################################################################
        
        sig_x = 1/(1 + np.exp(-x))
        ds = sig_x * (1- sig_x)
        #############################################################################
        #                              END OF YOUR CODE                             #
        #############################################################################
        return ds

    def ReLU(self, X):
        """
        Compute the ReLU activation for the input

        :param X: the input data coming out from one layer of the model (N, layer size)
        :return:
            out: the value after the ReLU activation is applied to the input (N, layer size)
        """
        out = None
        #############################################################################
        # TODO: Comput the ReLU activation on the input                          #
        #############################################################################
        
        out = np.maximum(0,X)  
        #############################################################################
        #                              END OF YOUR CODE                             #
        #############################################################################
        return out

    def ReLU_dev(self, X):
        """
        Compute the gradient ReLU activation for the input

        :param X: the input data coming out from one layer of the model (N, layer size)
        :return:
            out: gradient of ReLU given input X
        """
        out = None
        #############################################################################
        # TODO: Comput the gradient of ReLU activation                              #
        #############################################################################
        
        X[X<=0] = 0
        X[X>0] = 1
        out = X
        #############################################################################
        #                              END OF YOUR CODE                             #
        #############################################################################
        return out
