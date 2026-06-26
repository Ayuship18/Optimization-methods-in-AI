# Generator function for built-in range function

def my_range(start, stop = None, step=1):
    if stop is None: # handling the cases where only one argument is provided
        stop = start
        start = 0

        assert step > 0, f"only positive steps implemented in myrange: {step}"

        i = start
        while i < stop:
            yield i
            i += step

print(list(my_range(5)))        
print(list(my_range(2, 10)))
print(list(my_range(2, 10, 2)))
print(list(my_range(10, 2, -2)))  

def my_range_text(start, stop, step = 1):
    """enumerates the values from start in steps of size step that are
    less than stop."""

    assert step>0, f"only positive steps implemented in myrange: {step}"
    i = start
    while i<stop:
        yield i
        i += step

print("list(myrange(2,30,3)):",list(my_range_text(2,30,3)))
        