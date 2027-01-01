from Matrix import Matrix
from Vector import Vector
from Matrix_transformations import mat_vec_mul
import math

def eigenvalue_2x2(m) :
    b = -(m.data[0][0] + m.data[1][1])
    c = (m.data[0][0] * m.data[1][1]) - (m.data[0][1] * m.data[1][0])
    delta = b ** 2 - 4*c
    if delta < 0 :
        c1= complex(-b/2, delta**0.5 / 2)
        c2 = complex(-b/2, -delta**0.5 / 2)
        return (c1, c2)
    c1= (-b + delta**0.5) / 2
    c2= (-b - delta**0.5) / 2
    return (c1, c2)

def eigenvector_2x2(m, eigen) :
    a, b = float(m.data[0][0] - eigen), float(m.data[0][1])
    c, d = float(m.data[1][0]) , float(m.data[1][1] - eigen)
    print(a, b, c, d)

    if b != 1e-10:
        x = 1
        y = -a / b
    elif c != 1e-10:
        y = 1
        x = -d / c
    elif a == 1e-10 and d == 1e-10:
        return (1, 0)
    else :
        return None

    mag = (x**2 + y**2) ** 0.5

    return(x/mag, y/mag)