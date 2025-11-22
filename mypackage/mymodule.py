def top_n (items, n):
    '''
    Returns the top n items from the given list.

    Args:
        items (list): A list of comparable items.
        n (int): The number of top items to return.

    Returns:
        list: A list containing the top n items.
      
    Example:
        >>> top_n([5, 1, 3, 7, 2], 3)
        [7, 5, 3]
    
    '''
    for i in range(n): # Perform n passes of bubble sort
        
        for j in range(len(items) - 1 - i): # Last i elements are already sorted
            
            if items[j] > items[j + 1]:
                items[j], items[j + 1] = items[j + 1], items[j] # Swap if the element found is greater than the next element

    top_n = items[-n:] # Get the last n elements which are the largest
    return top_n[::-1] # Return them in descending order