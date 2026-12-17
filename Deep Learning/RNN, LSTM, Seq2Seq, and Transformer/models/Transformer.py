"""
Transformer model.  (c) 2021 Georgia Tech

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
from torch import nn
import random

####### Do not modify these imports.

class TransformerTranslator(nn.Module):
    """
    A single-layer Transformer which encodes a sequence of text and 
    performs binary classification.

    The model has a vocab size of V, works on
    sequences of length T, has an hidden dimension of H, uses word vectors
    also of dimension H, and operates on minibatches of size N.
    """
    def __init__(self, input_size, output_size, device, hidden_dim=128, num_heads=2, dim_feedforward=2048, dim_k=96, dim_v=96, dim_q=96, max_length=43):
        """
        :param input_size: the size of the input, which equals to the number of words in source language vocabulary
        :param output_size: the size of the output, which equals to the number of words in target language vocabulary
        :param hidden_dim: the dimensionality of the output embeddings that go into the final layer
        :param num_heads: the number of Transformer heads to use
        :param dim_feedforward: the dimension of the feedforward network model
        :param dim_k: the dimensionality of the key vectors
        :param dim_q: the dimensionality of the query vectors
        :param dim_v: the dimensionality of the value vectors
        """
        super(TransformerTranslator, self).__init__()
        assert hidden_dim % num_heads == 0
        
        self.num_heads = num_heads
        self.word_embedding_dim = hidden_dim
        self.hidden_dim = hidden_dim
        self.dim_feedforward = dim_feedforward
        self.max_length = max_length
        self.input_size = input_size
        self.output_size = output_size
        self.device = device
        self.dim_k = dim_k
        self.dim_v = dim_v
        self.dim_q = dim_q
        
        seed_torch(0)
        
        ##############################################################################
        # TODO:
        # Deliverable 1: Initialize what you need for the embedding lookup.          #
        # You will need to use the max_length parameter above.                       #
        # This should take 1-2 lines.                                                #
        # Initialize the word embeddings before the positional encodings.            #
        # Don’t worry about sine/cosine encodings- use positional encodings.         #
        ##############################################################################
        self.tok_embedding = nn.Embedding(input_size, hidden_dim)
        self.pos_embedding = nn.Embedding(max_length, hidden_dim)
        self.scale = torch.sqrt(torch.FloatTensor([hidden_dim])).to(device)
        ##############################################################################
        #                               END OF YOUR CODE                             #
        ##############################################################################
        
        
        ##############################################################################
        # Deliverable 2: Initializations for multi-head self-attention.              #
        # You don't need to do anything here. Do not modify this code.               #
        ##############################################################################
        
        # Head #1
        self.k1 = nn.Linear(self.hidden_dim, self.dim_k)
        self.v1 = nn.Linear(self.hidden_dim, self.dim_v)
        self.q1 = nn.Linear(self.hidden_dim, self.dim_q)
        
        # Head #2
        self.k2 = nn.Linear(self.hidden_dim, self.dim_k)
        self.v2 = nn.Linear(self.hidden_dim, self.dim_v)
        self.q2 = nn.Linear(self.hidden_dim, self.dim_q)
        
        self.softmax = nn.Softmax(dim=2)
        self.attention_head_projection = nn.Linear(self.dim_v * self.num_heads, self.hidden_dim)
        self.norm_mh = nn.LayerNorm(self.hidden_dim)

        
        ##############################################################################
        # TODO:
        # Deliverable 3: Initialize what you need for the feed-forward layer.        # 
        # Don't forget the layer normalization.                                      #
        ##############################################################################
        self.layer_norm_feedforward = nn.LayerNorm(hidden_dim)
        self.fc_1_feedforward = nn.Linear(hidden_dim, dim_feedforward)
        self.fc_2_feedforward = nn.Linear(dim_feedforward, hidden_dim)
        
        ##############################################################################
        #                               END OF YOUR CODE                             #
        ##############################################################################

        
        ##############################################################################
        # TODO:
        # Deliverable 4: Initialize what you need for the final layer (1-2 lines).   #
        ##############################################################################
        self.fc_out = nn.Linear(hidden_dim, output_size)
        ##############################################################################
        #                               END OF YOUR CODE                             #
        ##############################################################################

        
    def forward(self, inputs):
        """
        This function computes the full Transformer forward pass.
        Put together all of the layers you've developed in the correct order.

        :param inputs: a PyTorch tensor of shape (N,T). These are integer lookups.

        :returns: the model outputs. Should be scores of shape (N,T,output_size).
        """

        #############################################################################
        # TODO:
        # Deliverable 5: Implement the full Transformer stack for the forward pass. #
        # You will need to use all of the methods you have previously defined above.#
        # You should only be calling TransformerTranslator class methods here.      #
        #############################################################################
        # outputs = None
        embeddings = self.embed(inputs)
        outputs = self.multi_head_attention(embeddings)
        outputs = self.feedforward_layer(outputs)
        outputs = self.final_layer(outputs)

        ##############################################################################
        #                               END OF YOUR CODE                             #
        ##############################################################################
        return outputs
    
    
    def embed(self, inputs):
        """
        :param inputs: intTensor of shape (N,T)
        :returns embeddings: floatTensor of shape (N,T,H)
        """
        # embeddings = None
        #############################################################################
        # TODO:
        # Deliverable 1: Implement the embedding lookup.                            #
        # Note: word_to_ix has keys from 0 to self.vocab_size - 1                   #
        # This will take a few lines.                                               #
        #############################################################################
        batch_size = inputs.shape[0]
        seq_len = inputs.shape[1]
        
        pos = torch.arange(0, seq_len).unsqueeze(0).repeat(batch_size, 1).to(self.device)
        
        # embeddings = (self.tok_embedding(inputs) * self.scale) + self.pos_embedding(pos)
        embeddings = self.tok_embedding(inputs) + self.pos_embedding(pos)

        ##############################################################################
        #                               END OF YOUR CODE                             #
        ##############################################################################
        return embeddings
        
    def multi_head_attention(self, inputs):
        """
        :param inputs: float32 Tensor of shape (N,T,H)
        :returns outputs: float32 Tensor of shape (N,T,H)
        
        Traditionally we'd include a padding mask here, so that pads are ignored.
        This is a simplified implementation.
        """
        
        
        #############################################################################
        # TODO:
        # Deliverable 2: Implement multi-head self-attention followed by add + norm.#
        # Use the provided 'Deliverable 2' layers initialized in the constructor.   #
        #############################################################################
        # outputs = None
        batch_size = inputs.shape[0]
        self.head_dim = self.hidden_dim // self.num_heads
        scale = torch.sqrt(torch.FloatTensor([self.head_dim]))
        k1 = self.k1(inputs)
        v1 = self.v1(inputs)
        q1 = self.q1(inputs)
        d_k1 = q1.size()[-1]
        attn_logits = torch.matmul(q1, k1.transpose(-2, -1))
        attn_logits = attn_logits / np.sqrt(d_k1)
        attention1 = torch.softmax(attn_logits, dim=-1)
        values1 = torch.matmul(attention1,v1)
        # q1 = q1.view(batch_size, -1, self.num_heads, self.head_dim).permute(0, 2, 1, 3)
        # k1 = k1.view(batch_size, -1, self.num_heads, self.head_dim).permute(0, 2, 1, 3)
        # v1 = v1.view(batch_size, -1, self.num_heads, self.head_dim).permute(0, 2, 1, 3)
        # energy1 = torch.matmul(q1, k1.permute(0, 1, 3, 2)) / scale         
        # x1 = torch.softmax(energy1, dim = -1)
        # x1 = torch.matmul(x1, v1)
        # x1 = x1.permute(0, 2, 1, 3).contiguous()
        # x1 = x1.view(batch_size, -1, self.hidden_dim)
        # self.attention = nn.MultiheadAttention(self.hidden_dim,num_heads=self.num_heads)
        # attn1, attn1_weights = self.attention(q1, k1, v1)

        k2 = self.k2(inputs)
        v2 = self.v2(inputs)
        q2 = self.q2(inputs)
        d_k2 = q2.size()[-1]
        attn_logits = torch.matmul(q2, k2.transpose(-2, -1))
        attn_logits = attn_logits / np.sqrt(d_k2)
        attention2 = torch.softmax(attn_logits, dim=-1)
        values2 = torch.matmul(attention2,v2)
        # q2 = q2.view(batch_size, -1, self.num_heads, self.head_dim).permute(0, 2, 1, 3)
        # k2 = k2.view(batch_size, -1, self.num_heads, self.head_dim).permute(0, 2, 1, 3)
        # v2 = v2.view(batch_size, -1, self.num_heads, self.head_dim).permute(0, 2, 1, 3)
        # energy2 = torch.matmul(q2, k2.permute(0, 1, 3, 2)) / self.scale
        # x2 = torch.softmax(energy2, dim = -1)
        # x2 = torch.matmul(x2, v2)
        # x2 = x2.permute(0, 2, 1, 3).contiguous()
        # x2 = x2.view(batch_size, -1, self.hidden_dim)
        # attn2, attn2_weights = self.attention(q2, k2, v2)
        
        add = torch.cat((values1,values2),dim=-1)
        # print(self.dim_v * self.num_heads)
        # print(add.shape)
        # add = add.permute(0, 2, 1, 3)
        # add = add.reshape(inputs.shape[0],inputs.shape[1],self.dim_v * self.num_heads)
        # add = add.permute(2,0,1)
        out = self.attention_head_projection(add)
        outputs = self.norm_mh(inputs + out)
        
        ##############################################################################
        #                               END OF YOUR CODE                             #
        ##############################################################################
        return outputs
    
    
    def feedforward_layer(self, inputs):
        """
        :param inputs: float32 Tensor of shape (N,T,H)
        :returns outputs: float32 Tensor of shape (N,T,H)
        """
        
        #############################################################################
        # TODO:
        # Deliverable 3: Implement the feedforward layer followed by add + norm.    #
        # Use a ReLU activation and apply the linear layers in the order you        #
        # initialized them.                                                         #
        # This should not take more than 3-5 lines of code.                         #
        #############################################################################
        # outputs = None
        
        outputs = torch.relu(self.fc_1_feedforward(inputs))
        outputs = self.fc_2_feedforward(outputs)
        outputs = self.layer_norm_feedforward(inputs + outputs)

        ##############################################################################
        #                               END OF YOUR CODE                             #
        ##############################################################################
        return outputs
        
    
    def final_layer(self, inputs):
        """
        :param inputs: float32 Tensor of shape (N,T,H)
        :returns outputs: float32 Tensor of shape (N,T,V)
        """
        
        #############################################################################
        # TODO:
        # Deliverable 4: Implement the final layer for the Transformer Translator.  #
        # This should only take about 1 line of code.                               #
        #############################################################################
        # outputs = None
        # print(inputs.shape)
        outputs = self.fc_out(inputs)
        
        # citation: https://github.com/bentrevett/pytorch-seq2seq/blob/master/6%20-%20Attention%20is%20All%20You%20Need.ipynb
        # citation: https://uvadlc-notebooks.readthedocs.io/en/latest/tutorial_notebooks/tutorial6/Transformers_and_MHAttention.html
        

        ##############################################################################
        #                               END OF YOUR CODE                             #
        ##############################################################################
        return outputs
        

def seed_torch(seed=0):
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    torch.cuda.manual_seed(seed)
    torch.backends.cudnn.benchmark = False
    torch.backends.cudnn.deterministic = True