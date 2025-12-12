"""Class storing the polynomial"""

from typing import List

class Wielomian:
  
    def __init__(self, wspolczynniki):
        """Constructor of polynomial
            the table of coefficients is provided starting from the free coefficients and continuing with the increasing power of x
            i.e. a[i] is the coefficient next to x^i"""
        self.n = len(wspolczynniki)       # degree of the polynomial
        self.a = wspolczynniki.copy()        # table of the coefficients
        
    def wartosc(self, x):
        """Method calculating the value of the polynomial at the point x"""
        wart = self.a[0]
        for i in range(1, self.n):
            wart += self.a[i]*pow(x, i)
        return wart
    
    def pochodna(self):
        """Method calculating the derivative of the polynomial"""
        wsp : List = []
        for i in range(self.n-1):
            wsp.append(self.a[i+1] * (i+1))
        poch = Wielomian(wsp)
        return poch