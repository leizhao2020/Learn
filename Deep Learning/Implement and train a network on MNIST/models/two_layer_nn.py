""" 			  		 			     			  	   		   	  			  	
MLP Model.  (c) 2021 Georgia Tech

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

np.random.seed(1024)
from ._base_network import _baseNetwork


class TwoLayerNet(_baseNetwork):
    def __init__(self, input_size=28 * 28, num_classes=10, hidden_size=128):
        super().__init__(input_size, num_classes)

        self.hidden_size = hidden_size
        self._weight_init()

    def _weight_init(self):
        """
        initialize weights of the network
        :return: None; self.weights is filled based on method
        - W1: The weight matrix of the first layer of shape (num_features, hidden_size)
        - b1: The bias term of the first layer of shape (hidden_size,)
        - W2: The weight matrix of the second layer of shape (hidden_size, num_classes)
        - b2: The bias term of the second layer of shape (num_classes,)
        """

        # initialize weights
        self.weights['b1'] = np.zeros(self.hidden_size)
        self.weights['b2'] = np.zeros(self.num_classes)
        np.random.seed(1024)
        self.weights['W1'] = 0.001 * np.random.randn(self.input_size, self.hidden_size)
        np.random.seed(1024)
        self.weights['W2'] = 0.001 * np.random.randn(self.hidden_size, self.num_classes)

        # initialize gradients to zeros
        self.gradients['W1'] = np.zeros((self.input_size, self.hidden_size))
        self.gradients['b1'] = np.zeros(self.hidden_size)
        self.gradients['W2'] = np.zeros((self.hidden_size, self.num_classes))
        self.gradients['b2'] = np.zeros(self.num_classes)

    def forward(self, X, y, mode='train'):
        """
        The forward pass of the two-layer net. The activation function used in between the two layers is sigmoid, which
        is to be implemented in self.,sigmoid.
        The method forward should compute the loss of input batch X and gradients of each weights.
        Further, it should also compute the accuracy of given batch. The loss and
        accuracy are returned by the method and gradients are stored in self.gradients

        :param X: a batch of images (N, input_size)
        :param y: labels of images in the batch (N,)
        :param mode: if mode is training, compute and update gradients;else, just return the loss and accuracy
        :return:
            loss: the loss associated with the batch
            accuracy: the accuracy of the batch
            self.gradients: gradients are not explicitly returned but rather updated in the class member self.gradients
        """
        loss = None
        accuracy = None
        #############################################################################
        # TODO:                                                                     #
        #    1) Implement the forward process:                                      #
        #        1) Call sigmoid function between the two layers for non-linearity  #
        #        2) The output of the second layer should be passed to softmax      #
        #        function before computing the cross entropy loss                   #
        #    2) Compute Cross-Entropy Loss and batch accuracy based on network      #
        #       outputs                                                             #
        #############################################################################
        b1 = self.weights['b1']
        b2 = self.weights['b2']
        w1 = self.weights['W1']
        w2 = self.weights['W2']

        z1 = np.dot(X, w1) + b1
        a1 = _baseNetwork.sigmoid(self, z1)

        z2 = np.dot(a1, w2) + b2
        a2 = _baseNetwork.softmax(self, z2)

        y_pred = a2

        loss = _baseNetwork.cross_entropy_loss(self, y_pred,y)
        accuracy = _baseNetwork.compute_accuracy(self, y_pred,y)

        #############################################################################
        #                              END OF YOUR CODE                             #
        #############################################################################

        #############################################################################
        # TODO:                                                                     #
        #    1) Implement the backward process:                                     #
        #        1) Compute gradients of each weight and bias by chain rule         #
        #        2) Store the gradients in self.gradients                           #
        #    HINT: You will need to compute gradients backwards, i.e, compute       #
        #          gradients of W2 and b2 first, then compute it for W1 and b1      #
        #          You may also want to implement the analytical derivative of      #
        #          the sigmoid function in self.sigmoid_dev first                   #
        #############################################################################
        y_hot = _baseNetwork.one_hot(self, y)
        dLoss_ypred = - (np.divide(y_hot, y_pred) - np.divide(1 - y_hot, 1 - y_pred))    
        
        dLoss_z2 = dLoss_ypred * _baseNetwork.softmax_dev(self, z2)
        dLoss_a1 = np.dot(dLoss_z2, w2.T)
        dLoss_w2 = 1./a1.shape[1] * np.dot(a1.T, dLoss_z2)
        dLoss_b2 = 1./a1.shape[1] * np.dot(dLoss_z2, np.ones([dLoss_z2.shape[1],1])) 
                            
        dLoss_z1 = dLoss_a1 * _baseNetwork.sigmoid_dev(self, z1)        
        dLoss_a0 = np.dot(dLoss_z1, w1.T)
        dLoss_w1 = 1.0/(X.shape[1]) * np.dot(X.T, dLoss_z1)
        dLoss_b1 = 1.0/(X.shape[1]) * np.dot(dLoss_z1, np.ones([dLoss_z1.shape[1],1]))  
        
        # citation: https://medium.com/towards-data-science/coding-a-2-layer-neural-network-from-scratch-in-python-4dd022d19fd2
        
        self.gradients['W1'] = dLoss_w1
        self.gradients['b1'] = dLoss_b1
        self.gradients['W2'] = dLoss_w2
        self.gradients['b2'] = dLoss_b2

        #############################################################################
        #                              END OF YOUR CODE                             #
        #############################################################################

        return loss, accuracy
