def vector_sum(a: list[int|float], b: list[int|float]) -> list[int|float]:
    if (len(a)!= len(b)):
        return -1

    out = [(a_num + b_num) for a_num,b_num in zip(a,b)]
    return out;
    
    # Return the element-wise sum of vectors 'a' and 'b'.
    # If vectors have different lengths, return -1.
    