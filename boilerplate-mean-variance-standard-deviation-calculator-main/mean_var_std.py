import numpy as np

def calculate(list_of_nine_numbers):
    if len(list_of_nine_numbers) != 9:
        
        raise ValueError("List must contain nine numbers.")

    arr_flat = np.array(list_of_nine_numbers)
    arr_3x3 = arr_flat.reshape((3, 3))

    calculations = {
        'mean': [
            arr_3x3.mean(axis=0).tolist(),
            arr_3x3.mean(axis=1).tolist(),
            arr_flat.mean().tolist() 
        ],
        'variance': [
            arr_3x3.var(axis=0).tolist(),
            arr_3x3.var(axis=1).tolist(),
            arr_flat.var().tolist()
        ],
        'standard deviation': [
            arr_3x3.std(axis=0).tolist(),
            arr_3x3.std(axis=1).tolist(),
            arr_flat.std().tolist()
        ],
        'max': [
            arr_3x3.max(axis=0).tolist(),
            arr_3x3.max(axis=1).tolist(),
            arr_flat.max().tolist()
        ],
        'min': [
            arr_3x3.min(axis=0).tolist(),
            arr_3x3.min(axis=1).tolist(),
            arr_flat.min().tolist()
        ],
        'sum': [
            arr_3x3.sum(axis=0).tolist(),
            arr_3x3.sum(axis=1).tolist(),
            arr_flat.sum().tolist()
        ]
    }

    return calculations