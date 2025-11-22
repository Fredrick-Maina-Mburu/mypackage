from mypackage import mymodule

def test_top_n():
    '''
    test for my top_n function
    '''
    assert mymodule.top_n([5, 1, 3, 7, 2], 3) == [7, 5, 3] , 'incorrect'
    assert mymodule.top_n([10, 20, 30, 40, 50], 2) == [50, 40] , 'incorrect'
    assert mymodule.top_n([1, 2, 3, 4, 5], 5) == [5, 4, 3, 2, 1] , 'incorrect'
    assert mymodule.top_n([9, 8, 7, 6, 5], 1) == [9] , 'incorrect'