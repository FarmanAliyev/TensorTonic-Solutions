def robust_scaling(values: list) -> list:
    """
    Returns values centered by the median and scaled by the interquartile range.
    """
    arr = np.asarray(values)
    sorted_arr = np.sort(arr)

    arr_size = arr.shape[0] 
    if arr_size == 1:
        return [0]

    else: 
        # median of original array
        median = np.median(sorted_arr)
    
        # lower and upper quartile indexes
        idx_lower = arr_size//2
        idx_upper = arr_size//2 if arr_size%2==0 else (arr_size//2) + 1
    
        # lower and upper quartiles
        lower_quartile = np.median(sorted_arr[:idx_lower])
        upper_quartile = np.median(sorted_arr[idx_upper:]) 
    
        # IQR
        IQR = (upper_quartile - lower_quartile) 
        return (arr - median) if IQR == 0 else (arr - median) / IQR
        