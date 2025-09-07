import numpy as np

def calculate(list):
 if len(list) < 9:
        raise ValueError("List must contain nine numbers.")
 else:
     M = np.array(list).reshape(3,3)
     L = ['mean', 'variance','standard deviation', 'max', 'min', 'sum']
     S = [
            [M.mean(axis=0).tolist(), M.mean(axis=1).tolist(), M.flatten().mean().tolist()], 
            [M.var(axis=0).tolist(), M.var(axis=1).tolist(), M.flatten().var().tolist()], 
            [M.std(axis=0).tolist(), M.std(axis=1).tolist(), M.flatten().std().tolist()],
            [M.max(axis=0).tolist(), M.max(axis=1).tolist(), M.flatten().max().tolist()],
            [M.min(axis=0).tolist(), M.min(axis=1).tolist(), M.flatten().min().tolist()],
            [M.sum(axis=0).tolist(), M.sum(axis=1).tolist(), M.flatten().sum().tolist()],
        ]
     calculations = dict(zip(L, S))
 return calculations