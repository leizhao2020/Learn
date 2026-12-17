"""
2d Convolution Module.  (c) 2021 Georgia Tech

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


class Conv2D:
    '''
    An implementation of the convolutional layer. We convolve the input with out_channels different filters
    and each filter spans all channels in the input.
    '''

    def __init__(self, in_channels, out_channels, kernel_size=3, stride=1, padding=0):
        """
        :param in_channels: the number of channels of the input data
        :param out_channels: the number of channels of the output(aka the number of filters applied in the layer)
        :param kernel_size: the specified size of the kernel(both height and width)
        :param stride: the stride of convolution
        :param padding: the size of padding. Pad zeros to the input with padding size.
        """
        self.in_channels = in_channels
        self.out_channels = out_channels
        self.kernel_size = kernel_size
        self.stride = stride
        self.padding = padding

        self.cache = None

        self._init_weights()

    def _init_weights(self):
        np.random.seed(1024)
        self.weight = 1e-3 * np.random.randn(self.out_channels, self.in_channels, self.kernel_size, self.kernel_size)
        self.bias = np.zeros(self.out_channels)

        self.dx = None
        self.dw = None
        self.db = None

    def forward(self, x):
        """
        The forward pass of convolution
        :param x: input data of shape (N, C, H, W)
        :return: output data of shape (N, self.out_channels, H', W') where H' and W' are determined by the convolution
                 parameters. Save necessary variables in self.cache for backward pass
        """
        out = None
        #############################################################################
        # TODO: Implement the convolution forward pass.                             #
        # Hint: 1) You may use np.pad for padding.                                  #
        #       2) You may implement the convolution with loops                     #
        #############################################################################
        pad = self.padding
        stride = self.stride
        N, C, H, W = x.shape
        # N--number of image, C=self.in_channels--number of channel, H x W--image
        F = self.out_channels # F--number of filter
        K = self.kernel_size  # filter K x K
        H_out = int((H + 2 * pad - K) / stride + 1) # H'= H_out, W' = W_out
        W_out = int((W + 2 * pad - K) / stride + 1)
        out = np.zeros((N, F, H_out, W_out))

        x_padded = np.pad(x, ((0, 0), (0, 0), (pad, pad), (pad, pad)), mode='constant', constant_values=0)
        # only pad H and W, not N and C

        for n in range(N):
            for f in range(F):
                H_out_index = 0
                for i in range(0, H, stride):
                    W_out_index = 0
                    for j in range(0, W, stride):
                        out[n, f, H_out_index, W_out_index] = np.sum(x_padded[n, :, i:i+K, j:j+K] * self.weight[f, :, :, :]) + self.bias[f]
                        W_out_index += 1
                    H_out_index += 1

        # citation: https://www.kaggle.com/code/valentynsichkar/convolutional-neural-network-from-scratch-cifar10/notebook#Preparing-helper-functions-for-CNN
        # citation: https://github.com/zishansami102/CNN-from-Scratch/blob/master/CIFAR-10/convnet.py
        #############################################################################
        #                              END OF YOUR CODE                             #
        #############################################################################
        self.cache = x
        return out

    def backward(self, dout):
        """
        The backward pass of convolution
        :param dout: upstream gradients
        :return: nothing but dx, dw, and db of self should be updated
        """
        x = self.cache
        #############################################################################
        # TODO: Implement the convolution backward pass.                            #
        # Hint:                                                                     #
        #       1) You may implement the convolution with loops                     #
        #       2) don't forget padding when computing dx                           #
        #############################################################################
        pad = self.padding
        stride = self.stride
        N, C, H, W = x.shape
        # N--number of image, C=self.in_channels--number of channel, H x W--image
        F = self.out_channels # F--number of filter
        K = self.kernel_size  # filter K x K
        _, _, H_out, W_out = dout.shape # dout (N, F, H_out, W_out)

        dx = np.zeros_like(x)
        dw = np.zeros_like(self.weight)
        db = np.zeros_like(self.bias)

        x_padded = np.pad(x, ((0, 0), (0, 0), (pad, pad), (pad, pad)), mode='constant', constant_values=0)
        dx_padded = np.pad(dx, ((0, 0), (0, 0), (pad, pad), (pad, pad)), mode='constant', constant_values=0)

        for n in range(N):
            for f in range(F):
                for i in range(0, H, stride):
                    for j in range(0, W, stride):
                    
                        dx_padded[n, :, i:i+K, j:j+K] += self.weight[f, :, :, :] * dout[n, f, i, j]
                        dw[f, :, :, :] += x_padded[n, :, i:i+K, j:j+K] * dout[n, f, i, j]
                        db[f] += dout[n, f, i, j]

        dx = dx_padded[:, :, 1:-1, 1:-1]

        self.dx = dx
        self.dw = dw
        self.db = db
        
        # citation: https://www.kaggle.com/code/valentynsichkar/convolutional-neural-network-from-scratch-cifar10/notebook#Preparing-helper-functions-for-CNN
        # citation: https://github.com/zishansami102/CNN-from-Scratch/blob/master/CIFAR-10/convnet.py
        
        #############################################################################
        #                              END OF YOUR CODE                             #
        #############################################################################
