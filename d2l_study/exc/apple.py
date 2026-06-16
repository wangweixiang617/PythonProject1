import torch
# import rattler.libs as rl
# rl.Timer().stop_print()
from accelerate import Accelerator
import os
import sys
print(__file__)
print(os.path.abspath(__file__))
print(os.path.dirname(os.path.abspath(__file__)))
print("Python路径:", sys.executable)
print("sys.path:", sys.path)
print("当前工作目录:", os.getcwd())
print('aaa')
print('bbb')

accelerator = Accelerator()
print(accelerator.device)
# x= torch.arange(21)
# x.to('cpu')
# print(x)