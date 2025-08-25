from src.math_operations import add,sub

def add_test():
    assert add(2,3)==5
    assert add(5,6)==11

def sub_test():
    assert sub(3,3)==0
    assert sub(5,6)==-1