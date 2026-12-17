"""
2d Max Pooling Module.  (c) 2021 Georgia Tech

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

import numpy as np


class MaxPooling:
    """
    Max Pooling of input
    """

    def __init__(self, kernel_size, stride):
        self.kernel_size = kernel_size
        self.stride = stride
        self.cache = None
        self.dx = None

    def forward(self, x):
        """
        Forward pass of max pooling
        :param x: input, (N, C, H, W)
        :return: The output by max pooling with kernel_size and stride
        """
        out = None
        #############################################################################
        # TODO: Implement the max pooling forward pass.                             #
        # Hint:                                                                     #
        #       1) You may implement the process with loops                         #
        #############################################################################
        N, C, H, W = x.shape
        stride = self.stride
        K = self.kernel_size
        # max pooling with kernel_size and stride
        H_out = int((H - K) / stride + 1)
        W_out = int((W - K) / stride + 1)
        out = np.zeros((N, C, H_out, W_out))

        for n in range(N):
            for c in range(C):
                for i in range(H_out):
                    for j in range(W_out):
                        out[n, c, i, j] = np.max(x[n, c, i * stride : i * stride + K, j * stride : j * stride + K])
        
        # citation: https://towardsdatascience.com/forward-and-backward-propagation-of-pooling-layers-in-convolutional-neural-networks-11e36d169bec
        # citation: https://www.kaggle.com/code/valentynsichkar/convolutional-neural-network-from-scratch-cifar10/notebook#Preparing-helper-functions-for-CNN
        # citation: https://github.com/zishansami102/CNN-from-Scratch/blob/master/CIFAR-10/convnet.py
        
        #############################################################################
        #                              END OF YOUR CODE                             #
        #############################################################################
        self.cache = (x, H_out, W_out)
        return out

    def backward(self, dout):
        """
        Backward pass of max pooling
        :param dout: Upstream derivatives
        :return:
        """
        x, H_out, W_out = self.cache
        #############################################################################
        # TODO: Implement the max pooling backward pass.                            #
        # Hint:                                                                     #
        #       1) You may implement the process with loops                     #
        #       2) You may find np.unravel_index useful                             #
        #############################################################################
        N, C, H, W = x.shape
        stride = self.stride
        K = self.kernel_size
        
        dx = np.zeros_like(x)

        for n in range(N):
            for c in range(C):
                for i in range(H_out):
                    for j in range(W_out):
                        # # get the index in the region i,j where the value is the maximum
                        # i_t, j_t = np.where(np.max(x[n, c, i * stride : i * stride + pool_height, j * stride : j * stride + pool_width]) == x[n, c, i * stride : i * stride + pool_height, j * stride : j * stride + pool_width])
                        # i_t, j_t = i_t[0], j_t[0]
                        # # only the position of the maximum element in the region i,j gets the incoming gradient, the other gradients are zero
                        # dx[n, c, i * stride : i * stride + pool_height, j * stride : j * stride + pool_width][i_t, j_t] = dout[n, c, i, j]

                        pool_region = np.max(x[n, c, i * stride : i * stride + K, j * stride : j * stride + K])
                        pool_index = (pool_region == x[n, c, i * stride : i * stride + K, j * stride : j * stride + K])
                        dx[n, c, i * stride : i * stride + K, j * stride : j * stride + K] += dout[n, c, i, j] * pool_index
        self.dx = dx
        # citation: https://towardsdatascience.com/forward-and-backward-propagation-of-pooling-layers-in-convolutional-neural-networks-11e36d169bec
        # citation: https://www.kaggle.com/code/valentynsichkar/convolutional-neural-network-from-scratch-cifar10/notebook#Preparing-helper-functions-for-CNN
        # citation: https://github.com/zishansami102/CNN-from-Scratch/blob/master/CIFAR-10/convnet.py
        
        #############################################################################
        #                              END OF YOUR CODE                             #
        #############################################################################
