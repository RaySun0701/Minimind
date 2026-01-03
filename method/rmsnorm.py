import torch

# Take the reciprocal of the square root
t = torch.rsqrt(torch.tensor(4.0))
print(t)

# Create an all-ones tensor
t2 = torch.ones(3, 4)
print(t2)
