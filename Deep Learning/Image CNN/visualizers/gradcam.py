import torch
from torch.autograd import Function as TorchFunc
import torch.nn.functional as F
import numpy as np
from PIL import Image


# The "deconvolution" is equivalent to a backward pass through the network, except that 
# when propagating through a nonlinearity, its gradient is solely computed based on the 
# top gradient signal, ignoring the bottom input. In case of the ReLU nonlinearity this 
# amounts to setting to zero certain entries based on the top gradient. We propose to 
# combine these two methods: rather than masking out values corresponding to negative 
# entries of the top gradient ("deconvnet") or bottom data (backpropagation), we mask 
# out the values for which at least one of these values is negative.

class CustomReLU(TorchFunc):
    """
    Define the custom change to the standard ReLU function necessary to perform guided backpropagation.
    We have already implemented the forward pass for you, as this is the same as a normal ReLU function.
    """

    @staticmethod
    def forward(self, x):
        output = torch.addcmul(torch.zeros(x.size()), x, (x > 0).type_as(x))
        self.save_for_backward(x, output)
        return output

    @staticmethod
    def backward(self, dout):
        ##############################################################################
        # TODO: Implement this function. Perform a backwards pass as described in    #
        # the guided backprop paper ( there is also a brief description at the top   #
        # of this page).                                                             #
        # Note: torch.addcmul might be useful, and you can access  the input/output  #
        # from the forward pass with self.saved_tensors.
        # input:
        #   dout is the upstream gradient
        # output:
        #   return downstream gradient
        ##############################################################################
        input, output = self.saved_tensors
        grad_d = None
        grad_up = dout
        positive_mask_1 = (input > 0).type_as(dout)
        positive_mask_2 = (dout > 0).type_as(dout)
        grad_d = torch.addcmul(
            torch.zeros(
                input.size()).type_as(input),
            torch.addcmul(
                torch.zeros(
                    input.size()).type_as(input),
                dout,
                positive_mask_1),
            positive_mask_2)

        return grad_d

        # citation: https://paperswithcode.com/paper/grad-cam-visual-explanations-from-deep
        # citation: https://github.com/jacobgil/pytorch-grad-cam/blob/master/pytorch_grad_cam/guided_backprop.py
        ##############################################################################
        #                             END OF YOUR CODE                               #
        ##############################################################################


class GradCam:
    def __init__(self):
        self.activation_value = None
        self.gradient_value = None

    @staticmethod
    def guided_backprop(X_tensor, y_tensor, gc_model):
        """
        Compute a guided backprop visualization using gc_model for images X_tensor and 
        labels y_tensor.

        Input:
        - X_tensor: Input images; Tensor of shape (N, 3, H, W)
        - y: Labels for X; LongTensor of shape (N,)
        - model: A pretrained CNN that will be used to compute the guided backprop.

        Returns:
        - guided backprop: A numpy of shape (N, H, W, 3) giving the guided backprop for 
        the input images.
        """
        for param in gc_model.parameters():
            param.requires_grad = True

        for idx, module in gc_model.features._modules.items():
            if module.__class__.__name__ == 'ReLU':
                gc_model.features._modules[idx] = CustomReLU.apply
            elif module.__class__.__name__ == 'Fire':
                for idx_c, child in gc_model.features[int(idx)].named_children():
                    if child.__class__.__name__ == 'ReLU':
                        gc_model.features[int(idx)]._modules[idx_c] = CustomReLU.apply
        ##############################################################################
        # TODO: Implement guided backprop as described in paper.                     #
        # (Hint): Now that you have implemented the custom ReLU function, this       #
        # method will be similar to a single training iteration.                     #
        #                                                                            #
        # Also note that the output of this function is a numpy.                     #
        ##############################################################################
        input_img = X_tensor.requires_grad_(True)

        out = gc_model.forward(X_tensor)

        one_hot = np.zeros((1, out.size()[-1]), dtype=np.float32)
        one_hot[0][y_tensor] = 1
        one_hot = torch.from_numpy(one_hot).requires_grad_(True)
        one_hot = torch.sum(one_hot * out)
        one_hot.backward(retain_graph=True)

        output = input_img.grad.cpu().data.numpy()
        
        output = output[0, :, :, :]
        # loss = out[0, y_tensor]
        # loss.backward(retain_graph=True)

        # output = X_tensor.grad.cpu().data.numpy()
        # output = output[0, :, :, :]
        # output = output.transpose((1, 2, 0))
        print(output.shape)
        return output
        # citation: https://github.com/jacobgil/pytorch-grad-cam/blob/60cf39d6eb0e344d6921e62d42399a7fdf7cde57/pytorch_grad_cam/guided_backprop.py
        ##############################################################################
        #                             END OF YOUR CODE                               #
        ##############################################################################

    def grad_cam(self, X_tensor, y_tensor, gc_model):
        """
        Input:
        - X_tensor: Input images; Tensor of shape (N, 3, H, W)
        - y: Labels for X; LongTensor of shape (N,)
        - model: A pretrained CNN that will be used to compute the gradcam.
        """
        conv_module = gc_model.features[12]
        self.gradient_value = None  # Stores gradient of the module you chose above during a backwards pass.
        self.activation_value = None  # Stores the activation of the module you chose above during a forwards pass.

        def gradient_hook(a, b, gradient):
            self.gradient_value = gradient[0]

        def activation_hook(a, b, activation):
            self.activation_value = activation

        conv_module.register_forward_hook(activation_hook)
        conv_module.register_backward_hook(gradient_hook)
        ##############################################################################
        # TODO: Implement GradCam as described in paper.                             #
        #                                                                            #
        # Compute a gradcam visualization using gc_model and convolution layer as    #
        # conv_module for images X_tensor and labels y_tensor.                       # 
        #                                                                            #
        # Hint: All recipe steps can be vectorized. However, if you are stuck on     #
        # vectorizing the weighting of activations by gradients, you can use a       #
        # for-loop for this step. This will work but it is not the recommended       #
        # approach.                                                                  #
        #                                                                            #
        # Return:                                                                    #
        # If the activation map of the convolution layer we are using is (K, K) ,    #
        # student code should end with assigning a numpy of shape (N, K, K) to       #
        # a variable 'cam'. Instructor code would then take care of rescaling it     #
        # back                                                                       #
        ##############################################################################
        
        out = gc_model.forward(X_tensor)

        one_hot = np.zeros((1, out.size()[-1]), dtype=np.float32)
        one_hot[0][y_tensor] = 1
        one_hot = torch.from_numpy(one_hot).requires_grad_(True)
        
        one_hot = torch.sum(one_hot * out)

        conv_module.zero_grad()
        gc_model.zero_grad()
        one_hot.backward(retain_graph=True)

        # grads_val = conv_module.gradients[-1].cpu().data.numpy()
        grads_val = self.gradient_value.cpu().data.numpy()
        # target = gc_model.features[-1]
        # target = target.cpu().data.numpy()[0, :]
        target = self.activation_value.cpu().data.numpy()[0, :]
        
        weights = np.mean(grads_val, axis=(2, 3))[0, :]
        # print(target.shape)
        cam = np.zeros(target.shape[1:], dtype=np.float32)
        
        
        for i, w in enumerate(weights):
            cam += w * target[i, :, :]

        cam.reshape([])
        print(cam.shape)
        
        cam = np.maximum(cam, 0)
        # cam = np.reshape(cam,X_tensor.shape[0])
        # citation: https://medium.com/the-owl/gradcam-in-pytorch-7b700caa79e5
        # citation: https://www.kaggle.com/code/debarshichanda/gradcam-visualize-your-cnn#Let's-Visualize-the-6th-Convolutional-Block
        # citation: https://github.com/kazuto1011/grad-cam-pytorch/blob/master/grad_cam.py
        # citation: https://github.com/utkuozbulak/pytorch-cnn-visualizations/blob/master/src/gradcam.py
        ##############################################################################
        #                             END OF YOUR CODE                               #
        ##############################################################################

        # Rescale GradCam output to fit image.
        cam_scaled = []
        for i in range(cam.shape[0]):
            cam_scaled.append(np.array(Image.fromarray(cam[i]).resize(X_tensor[i, 0, :, :].shape, Image.BICUBIC)))
        cam = np.array(cam_scaled)
        cam -= np.min(cam)
        cam /= np.max(cam)
        return cam
