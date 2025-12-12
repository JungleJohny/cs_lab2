"""Class running the simple iteration method"""

import uklad
import math
import numpy as np
from typing import List

class IteracjaProsta:
  
    def __init__(self, ukl):
        """Constructor of the problem"""
        self.n = ukl.A.shape[0]                   # dimension of the matrix
        self.u = uklad.Uklad(self.n)              # system of linear equations
        self.u.zadaj_uklad(ukl.A, ukl.B)          # defines the system
        self.X = np.zeros([self.n, 1])            # current approximation
        self.Xp = np.zeros([self.n, 1])           # previous approximation (current but one)
        self.D = np.zeros([self.n, self.n])       # matrix D
        self.C = np.zeros([self.n, 1])            # vector C
        self.normy: List = []                     # list of norms
        self.kmax = 100000                        # maximal no of iterations
    
    def przygotuj(self):
        """Method producing matrix D and vector C
            it returns:
            1 - if the method can be applied
            0 - if the method cannot be applied"""
        for i in range(self.n):
            if self.u.A[i, i] == 0:
                # if it is 0, search below for a row with a nonzero element
                k = 1
                while (k < self.n):
                    if self.u.A[k, i] == 0:
                        k += 1
                    else:
                        break
                else:
                    # if there is no such row
                    # the information is printed and 0 is returned
                    print("For this system it is not possible to apply the simple iteration method.")
                    return 0
                # if such a row is found - it is changed with the i-th one
                self.u.A[[i, k], :] = self.u.A[[k, i], :]
                self.u.B[[i, k], 0] = self.u.B[[k, i], 0]
            for j in range(self.n):
                self.D[i, j] = -self.u.A[i, j] / self.u.A[i, i]
            self.D[i, i] = 0.0;
            self.C[i, 0] = self.u.B[i, 0] / self.u.A[i, i]
        return 1
        
    def iteruj(self, iteracje, norma, wyswietlaj = 0, X0 = None):
        """It runs the indicated no. of iterations, starting with X0
            or with C, if X0 is not determined.
            Parameter norma is described in the class Uklad
            Additional parameter:
            - wyswietlaj - it allows to print the calculated iterations"""
        if X0 is None:
            X0 = self.C.copy()
        self.Xp = X0.copy()
        # resetujemy liste norm
        self.normy = []
        self.normy.append(self.u.norma_wektora(norma, X0))
        k = 0
        while k < iteracje:
            for i in range(self.n):
                self.X[i] = self.D[i, :]@self.Xp + self.C[i]
            k += 1
            self.normy.append(self.u.norma_wektora(norma, self.X))
            self.Xp = self.X.copy()
            if wyswietlaj == 1:
                self.wypisz_rozwiazanie(k)               
    
    def iteruj_roznica(self, eps, norma, wyswietlaj = 0, X0 = None):
        """It runs the iterations until the norm of the difference
            of the two consequtive approximations is not greater than eps,
            starting with X0 or with C, if X0 is not determined.
            The method returns the no. of executed iterations or 0 
            if the method cannot be applied, i.e. if the no. of iterations
            is larger than the given one.
            Parameter norma is described in the class Uklad
            Additional parameter:
            - wyswietlaj - it allows to print the calculated iterations"""
        if X0 is None:
            X0 = self.C.copy()
        self.Xp = X0.copy()
        # resetujemy liste norm
        self.normy = []
        self.normy.append(self.u.norma_wektora(norma, X0))
        roznica = 1000.0
        k = 0
        while roznica > eps:
            k += 1
            for i in range(self.n):
                self.X[i] = self.D[i, :]@self.Xp + self.C[i]
            self.normy.append(self.u.norma_wektora(norma, self.X))
            roznica = self.u.norma_roznicy_wektorow(norma, self.Xp, self.X)
            self.Xp = self.X.copy()
            if wyswietlaj == 1:
                self.wypisz_rozwiazanie(k)
            if k > self.kmax:
                print("Liczba iteracji przekroczyla ustalony limit")
                return 0
        return k
    
    def iteruj_twierdzenie(self, eps, norma, wyswietlaj = 0, X0 = None):
        """It runs the no. of iterations implied by the theorem,
            starting with X0 or with C, if X0 is not determined.
            Parameter norma is described in the class Uklad
            Additional parameter:
            - wyswietlaj - it allows to print the calculated iterations
            The method returns no. of iterations done or 0, 
            if the method cannot be applied"""
        if X0 is None:
            X0 = self.C.copy()
        norma_D = self.u.norma_macierzy(norma, self.D)
        if norma_D < 1:
            self.Xp = X0.copy()
            # resetujemy liste norm
            self.normy = []
            self.normy.append(self.u.norma_wektora(norma, X0))
            k = 1
            for i in range(self.n):
                self.X[i] = self.D[i, :]@self.Xp + self.C[i]
            if wyswietlaj == 1:
                self.wypisz_rozwiazanie(k)
            self.normy.append(self.u.norma_wektora(norma, X0))
            norma_dX = self.u.norma_roznicy_wektorow(norma, self.X, self.Xp)
            iteracje = math.log(eps*(1-norma_D)/norma_dX)/math.log(norma_D)-1
            self.Xp = self.X.copy()
            while k < iteracje:
                k += 1
                self.X = self.C + self.D@self.Xp
                self.normy.append(self.u.norma_wektora(norma, self.X))
                self.Xp = self.X.copy()
                if wyswietlaj == 1:
                    self.wypisz_rozwiazanie(k)
            return k
        else:
            print("Nie mozna zastosowac tej metody.")
            return 0
    
    def wypisz_uklad(self):
        """Method displaying the system"""
        self.u.wypisz_uklad()
    
    def wypisz_macierze_iteracji(self):
        """Method displaying the matrices D and C"""
        self.u.wypisz_macierze(self.D, self.C)
    
    def wypisz_rozwiazanie(self, iteracja):
        """Method displaying the vector of solutions"""
        print(f"X({iteracja}) = {self.X[:, 0]}")
        
    def wypisz_normy(self):
        """Method displaying the list of norms"""
        for i in range(len(self.normy)):
            print(f"||X({i})|| = {self.normy[i]}") 

    def sprawdz_rozwiazanie(self, norma):
        """Method checking the accuracy of the solution"""
        return self.u.sprawdz_rozwiazanie(norma, self.X)