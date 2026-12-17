"""
LSTM model.  (c) 2021 Georgia Tech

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
import torch
import torch.nn as nn


class LSTM(nn.Module):
    # An implementation of naive LSTM using Pytorch Linear layers and activations
    # You will need to complete the class init function, forward function and weight initialization

    def __init__(self, input_size, hidden_size):
        """ Init function for LSTM class
            Args:
                input_size (int): the number of features in the inputs.
                hidden_size (int): the size of the hidden layer
            Returns: 
                None
        """
        super(LSTM, self).__init__()

        self.input_size = input_size
        self.hidden_size = hidden_size

        ################################################################################
        # TODO:                                                                        #
        #   Declare LSTM weights and attributes in order specified below to pass GS.   #
        #   You should include weights and biases regarding using nn.Parameter:        #
        #       1) i_t: input gate                                                     #
        #       2) f_t: forget gate                                                    #
        #       3) g_t: cell gate, or the tilded cell state                            #
        #       4) o_t: output gate                                                    #
        #   for each equation above, initialize the weights,biases for input prior     #
        #   to weights, biases for hidden.                                             #
        #   You also need to include correct activation functions                      #
        ################################################################################

        # # i_t: input gate
        # # self.i_t_linear_i = nn.Linear(self.input_size,self.hidden_size)
        # self.i_t_Wii = torch.Tensor(self.input_size,self.hidden_size)
        # self.i_t_bii = torch.Tensor(self.hidden_size)
        # # self.i_t_linear_h = nn.Linear(self.hidden_size,self.hidden_size)
        # self.i_t_Whi = torch.Tensor(self.hidden_size,self.hidden_size)
        # self.i_t_bhi = torch.Tensor(self.hidden_size)

        # # f_t: the forget gate
        # # self.f_t_linear_i = nn.Linear(self.input_size,self.hidden_size)
        # self.f_t_Wif = torch.Tensor(self.input_size,self.hidden_size)
        # self.f_t_bif = torch.Tensor(self.hidden_size)
        # # self.f_t_linear_h = nn.Linear(self.hidden_size,self.hidden_size)
        # self.f_t_Whf = torch.Tensor(self.hidden_size,self.hidden_size)
        # self.f_t_bhf = torch.Tensor(self.hidden_size)

        # # g_t: the cell gate
        # # self.g_t_linear_i = nn.Linear(self.input_size,self.hidden_size)
        # self.g_t_Wig = torch.Tensor(self.input_size,self.hidden_size)
        # self.g_t_big = torch.Tensor(self.hidden_size)
        # # self.g_t_linear_h = nn.Linear(self.hidden_size,self.hidden_size)
        # self.g_t_Whg = torch.Tensor(self.hidden_size,self.hidden_size)
        # self.g_t_bhg = torch.Tensor(self.hidden_size)

        # # o_t: the output gate
        # # self.o_t_linear_i = nn.Linear(self.input_size,self.hidden_size)
        # self.o_t_Wio = torch.Tensor(self.input_size,self.hidden_size)
        # self.o_t_bio = torch.Tensor(self.hidden_size)
        # # self.o_t_linear_h = nn.Linear(self.hidden_size,self.hidden_size)
        # self.o_t_Who = torch.Tensor(self.hidden_size,self.hidden_size)
        # self.o_t_bho = torch.Tensor(self.hidden_size)

        # i_t: input gate
        # self.i_t_linear_i = nn.Linear(self.input_size,self.hidden_size)
        self.i_t_Wii = nn.Parameter(torch.Tensor(self.input_size,self.hidden_size))
        self.i_t_bii = nn.Parameter(torch.Tensor(self.hidden_size))
        # self.i_t_linear_h = nn.Linear(self.hidden_size,self.hidden_size)
        self.i_t_Whi = nn.Parameter(torch.Tensor(self.hidden_size,self.hidden_size))
        self.i_t_bhi = nn.Parameter(torch.Tensor(self.hidden_size))

        # f_t: the forget gate
        # self.f_t_linear_i = nn.Linear(self.input_size,self.hidden_size)
        self.f_t_Wif = nn.Parameter(torch.Tensor(self.input_size,self.hidden_size))
        self.f_t_bif = nn.Parameter(torch.Tensor(self.hidden_size))
        # self.f_t_linear_h = nn.Linear(self.hidden_size,self.hidden_size)
        self.f_t_Whf = nn.Parameter(torch.Tensor(self.hidden_size,self.hidden_size))
        self.f_t_bhf = nn.Parameter(torch.Tensor(self.hidden_size))

        # g_t: the cell gate
        # self.g_t_linear_i = nn.Linear(self.input_size,self.hidden_size)
        self.g_t_Wig = nn.Parameter(torch.Tensor(self.input_size,self.hidden_size))
        self.g_t_big = nn.Parameter(torch.Tensor(self.hidden_size))
        # self.g_t_linear_h = nn.Linear(self.hidden_size,self.hidden_size)
        self.g_t_Whg = nn.Parameter(torch.Tensor(self.hidden_size,self.hidden_size))
        self.g_t_bhg = nn.Parameter(torch.Tensor(self.hidden_size))

        # o_t: the output gate
        # self.o_t_linear_i = nn.Linear(self.input_size,self.hidden_size)
        self.o_t_Wio = nn.Parameter(torch.Tensor(self.input_size,self.hidden_size))
        self.o_t_bio = nn.Parameter(torch.Tensor(self.hidden_size))
        # self.o_t_linear_h = nn.Linear(self.hidden_size,self.hidden_size)
        self.o_t_Who = nn.Parameter(torch.Tensor(self.hidden_size,self.hidden_size))
        self.o_t_bho = nn.Parameter(torch.Tensor(self.hidden_size))
    
        self.init_weights()

    def init_weights(self):
        stdv = 1.0 / np.sqrt(self.hidden_size)
        for weight in self.parameters():
            weight.data.uniform_(-stdv, stdv)    
        
        ################################################################################
        #                              END OF YOUR CODE                                #
        ################################################################################
        self.init_hidden()

    def init_hidden(self):
        for p in self.parameters():
            if p.data.ndimension() >= 2:
                nn.init.xavier_uniform_(p.data)
            else:
                nn.init.zeros_(p.data)

    def forward(self, x: torch.Tensor, init_states=None):
        """Assumes x is of shape (batch, sequence, feature)"""

        ################################################################################
        # TODO:                                                                        #
        #   Implement the forward pass of LSTM. Please refer to the equations in the   #
        #   corresponding section of jupyter notebook. Iterate through all the time    #
        #   steps and return only the hidden and cell state, h_t and c_t.              # 
        #   Note that this time you are also iterating over all of the time steps.     #
        ################################################################################
        # h_t, c_t = None, None
        seq_len = x.shape[1]
        batch_size = x.shape[0]
        if init_states is None:
            h_t = torch.zeros(batch_size, self.hidden_size).to(x.device)
            c_t = torch.zeros(batch_size, self.hidden_size).to(x.device)
        else:
            h_t, c_t = init_states
        
        
        for i in range(seq_len):
            x_t = x[:,i,:]
            
            self.i_t = torch.sigmoid(x_t@self.i_t_Wii + self.i_t_bii + h_t@self.i_t_Whi + self.i_t_bhi)
            self.f_t = torch.sigmoid(x_t@self.f_t_Wif + self.f_t_bif + h_t@self.f_t_Whf + self.f_t_bhf)
            self.g_t = torch.tanh(x_t@self.g_t_Wig + self.g_t_big + h_t@self.g_t_Whg + self.g_t_bhg)
            self.o_t = torch.sigmoid(x_t@self.o_t_Wio + self.o_t_bio + h_t@self.o_t_Who + self.o_t_bho)
            # for j in range(1,batch_size-1):
            #     c_t[j,:] = self.f_t*c_t[j-1,:] + self.i_t*self.g_t
            #     h_t[j,:] = self.o_t*(nn.Tanh(c_t[j,:]))
            c_t = self.f_t * c_t + self.i_t * self.g_t
            h_t = self.o_t * torch.tanh(c_t)
        # citation: https://www.analyticsvidhya.com/blog/2022/01/the-complete-lstm-tutorial-with-implementation/
        # citation: https://www.kaggle.com/code/navjindervirdee/lstm-neural-network-from-scratch
        # citation: https://blog.floydhub.com/long-short-term-memory-from-zero-to-hero-with-pytorch/
        # citation: https://towardsdatascience.com/building-a-lstm-by-hand-on-pytorch-59c02a4ec091
        ################################################################################
        #                              END OF YOUR CODE                                #
        ################################################################################
        return (h_t, c_t)
