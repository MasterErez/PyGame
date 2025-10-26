class matrix:
    def __init__(self,vect_a,vect_b):
        """
        initializes the matrix
        :param vect_a: first column
        :type: vector
        :param vect_b: second column
        :type: vector
        """
        self._vect_a = vect_a
        self._vect_b = vect_b

    @property
    def matrix(self):
        return self._vect_a,self._vect_b

    @matrix.setter
    def matrix(self,val):
        self._vect_a = val[0]
        self._vect_b = val[1]

