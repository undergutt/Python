import math

def square_square(left: float, right: float, up: float, down: float, diagonal: float) -> float:
    p1 = (left + up + diagonal)/2
    p2 = (right + down + diagonal)/2
    S1 = math.sqrt(p1*(p1-left)*(p1-up)*(p1-diagonal))
    S2 = math.sqrt(p2*(p2-right)*(p2-down)*(p2-diagonal))
    return S1 + S2