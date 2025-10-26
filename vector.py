from pygame.transform import scale


class vector:
    def __init__(self,x,y):
        self._x = x
        self._y = y

    @property
    def vector(self):
        return self._x,self._y
    @vector.setter
    def vector(self,val):
        self._x = val[0]
        self._y = val[1]

    @staticmethod
    def add(vect_a, vect_b):
        """
        adds two vectors
        :param vect_a: first vector
        :type: vector
        :param vect_b: second vector
        :type: vector
        :return: the sum of the vectors
        :rtype: vector
        """
        return vector(vect_a.vector[0]+vect_b.vector[0],vect_a.vector[1]+vect_b.vector[1])

    @staticmethod
    def mult(vect, scaler):
        """
        multiply vector by a scaler
        :param vect: the vector
        :type: vector
        :param scaler: the scaler to multiply
        :type: int
        :return: scale * vector
        :rtype: vector
        """
        return vector(scaler * vect.vector[0], scaler * vect.vector[1])

    @staticmethod
    def mult_by_matrix(matrix,vect):
        """
        applies the matrix to the vector
        :param matrix: the matrix to use
        :type: matrix
        :param vect: the vector to use
        :type: vector
        :return: the vector after applying the matrix to it
        """
        return vector.add(vector.mult(matrix.matrix[0],vect.vector[0]), vector.mult(matrix.matrix[1],vect.vector[1]))

    def add_into(self,vect):
        """
        adds the param vect into the current vector
        :param vect: the vector to add
        :type: vector
        :return: None
        """
        self._x += vect[0]
        self._y += vect[1]

    def scale(self,scaler):
        """
        scales the current vector
        :param scaler: the multiplier
        :type: int
        :return: None
        """
        self._x *= scaler
        self._y *= scaler

    def transform(self,matrix):
        """
        linear transformation by matrix
        :param matrix: the matrix used to transform
        :type: matrix
        :return: None
        """
        self.vector = vector.mult_by_matrix(matrix,self).vector

    def __str__(self):
        return "({},{})".format(self._x,self._y)