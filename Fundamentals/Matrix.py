class Matrix:
    def __init__(self, data) :
        self.data = list(row for row in data)
        self.rows = len(self.data)
        self.cols = len(self.data[0])
        self.shape = (self.rows, self.cols)

    def __repr__(self) :
        rows = "\n".join(str(a)  for a in self.data)
        return f"Matrix shape: {self.shape} \n {rows}"

    def __add__(self, other) :
        return Matrix([[self.data[i][j] + other.data[i][j]
                        for j in range(self.cols)] for i in range(self.rows)])

    def __sub__(self, other):
        return Matrix([[self.data[i][j] - other.data[i][j]
                        for j in range(self.cols)] for i in range(self.rows)])

    def scalar_multiply(self, scalar) :
        return Matrix([
            [self.data[i][j] * scalar for j in range(self.cols)]
            for i in range(self.rows)
        ])

    def element_wise_multiply(self, other) :
        return Matrix([
            [self.data[i][j] * other.data[i][j] for j in range(self.cols)]
            for i in range(self.rows)
        ])

    def matmul(self, other) :
        return Matrix([[sum(self.data[i][j] * other.data[j][k] for j in range(other.rows))
                            for i in range(other.cols)] for k in range(self.rows)])

    def transpose(self) :
        return Matrix([[self.data[i][j] for i in range(self.rows)] for j in range(self.cols)])

    def detriminant(self) :
        m = self.data.copy()
        det = 1
        for i in range(self.cols) :
            pivot = next((r for r in range(i, self.cols) if m[r][i] != 0), None)
            if pivot is None :
                return 0
            if pivot != i :
                m[pivot], m[i] = m[pivot], m[i]
                det *= -1
            det *= m[i][i]
            for j in range(self.rows) :
                factor = m[j][i] / m[i][i]
                for k in range(self.cols) :
                    m[j][k] -= factor * m[i][k]

    def identity() :
        return Matrix([[1, 0], [0, 1]])

        return det