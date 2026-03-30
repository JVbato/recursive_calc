def add_num(x: int, y: int) -> int:
    if y == 0:
        return x
    else:
        if y < 0:
            return add_num(x - 1, y + 1)
        else:
            return add_num(x + 1, y - 1)
        
def multiply_num(x: int, y: int, z: int=0) -> int:
    if x == 0 or y == 0:
        return 0
    if (y == 1 and x > 0) or (y == -1 and x < 0):

        if add_num(z, x) < 0:
            return add_num(z, x) - add_num(z, x) - add_num(z, x)
        else:
            return add_num(z, x)
    
    elif (y == -1 and x > 0) or (y == 1 and x < 0):

        if add_num(z, x) > 0:
            return add_num(z, x) - add_num(z, x) - add_num(z, x)
        else:
            return add_num(z, x)
    
    else:
        if y > 1:
            return multiply_num(x, y - 1, add_num(z, x))
        else:
            return multiply_num(x, y + 1, add_num(z, x))


print(multiply_num(10000, 100000))

    

