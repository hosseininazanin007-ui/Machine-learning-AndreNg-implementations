import math
from Matrix import Matrix
from Vector import Vector
def rotation_2d(theta) :
    cos = math.cos(theta)
    sin = math.sin(theta)
    return Matrix([[cos, -sin], [sin, cos]])

def scaling_2d(x, y) :
    return Matrix([[x, 0], [0, y]])

def shearing_2d(kx, ky) :
    return Matrix([[1, kx], [ky, 1]])

def reflect_y() :
    return Matrix([[-1, 0], [0, 1]])

def reflect_x() :
    return Matrix([[1, 0], [0, -1]])

def mat_vec_mul(mat: Matrix, vec: Vector) :
    return [
        [sum(mat.data[i][j] * vec.data[j] for j in range(vec.size))]
        for i in range(mat.cols)
    ]

R = rotation_2d(math.pi / 2)
S = scaling_2d(2, 0.5)

rotate_then_scale = Matrix.matmul(S, R)
scale_then_rotate = Matrix.matmul(R, S)

point = Vector([1.0, 0.0])
result1 = mat_vec_mul(rotate_then_scale, point)
result2 = mat_vec_mul(scale_then_rotate, point)

print(f"Rotate 90 then scale: ({result1})")
print(f"Scale then rotate 90: ({result2})")
print(f"Same? {result1 == result2}")