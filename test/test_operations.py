from src.math_operations import add,sub
def test_add():
    assert add(2,3)==5
    assert add (4,5)==9
    assert add(-3,-2)==-5


def test_sub():
    assert add(3,2)==1
    assert add (4,1)==3
    assert add(3,-2)==5