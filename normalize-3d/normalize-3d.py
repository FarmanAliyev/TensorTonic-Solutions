import numpy as np

def normalize_3d(v: list) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as v.
    """

    '''
    First solution
    '''

    # # Define function to find normalization for single vector
    # def vector_normalized(vector: np.ndarray) -> np.ndarray:
    #     norm = np.sqrt(np.sum(vector**2))
    #     return np.zeros(3) if norm == 0 else vector / norm 

    # # candidate vectors
    # vectors = np.array(v, dtype=float)

    # # will help to work with single vector (3, ) and batch of vectors (N, 3)
    # dim = np.ndim(vectors)

    
    # if dim == 1:
    #     return vector_normalized(vectors)
    # else:
    #     for i in range(vectors.shape[0]):
    #       vectors[i] = vector_normalized(vectors[i])  
    #     return vectors


    '''
    Second solution
    '''

    # Create a new numpy array
    vectors = np.array(v, dtype=float)

    # Dimension of the array
    dim = np.ndim(vectors)

    
    if dim == 1:
        norm = np.sqrt(np.sum(vectors**2))
        return np.zeros_like(vectors) if norm == 0 else vectors / norm
    else: 
        norms = np.sqrt(np.sum(vectors**2, axis=1, keepdims=True))
        res = np.divide(vectors, norms, out=np.zeros_like(vectors), where= norms!=0)
        return res

    