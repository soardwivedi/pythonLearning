# PyTorch Introduction
# PyTorch is a Python library for building and training neural networks.
# In your code, you import it with the name torch:
# import torch

# Why PyTorch
# Neural networks are the technology behind modern AI, like image recognition, speech recognition and chatbots.
# A neural network learns from examples. While it learns, it does millions of small calculations with numbers.
# Writing all those calculations yourself in plain Python would be slow and hard.
# PyTorch does the hard parts for you.

# What is PyTorch?
# PyTorch is a free, open source Python library for deep learning (machine learning with neural networks that have many layers).
# It stores numbers in tensors, and calculates with many numbers at once.
# It finds out how to change a model to make it better. This is called computing gradients.
# It has ready-made building blocks for neural networks.
# It can run the calculations on a GPU (a graphics card), which is much faster for big models.

# Many of the AI models you hear about today are built with PyTorch.

# PyTorch Example
# This code puts three numbers in a tensor, and multiplies all of them by 2 at once:


# Example
# Multiply all numbers in a tensor by 2:

import torch 
x = torch.tensor([1,2,3])

print(x*2)  