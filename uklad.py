"""Class saving the system of equations and providing some useful methods"""

import numpy as np

class Uklad:
  
    def __init__(self, wymiar=10):
        """Constructor determining the system"""
        self.n = wymiar            # maximal dimension of the matrix
        self.A = np.zeros([self.n, self.n])
        self.B = np.zeros([self.n, 1])
    
    def losuj_uklad(self):
        """Drawing a system"""
        self.A = np.random.random([self.n, self.n])
        self.B = np.random.random([self.n, 1])
        
    def losuj_uklad_symetryczny_dodatnio_okreslony(self, alfa = 0.3):
        """Drawing a symmetric positive definite system
            diagoanally dominant in each row,
            the degree of dominance describes the parameter alfa in (0,1)
            - the bigger value of the parameter, the greater dominance"""
        C = (np.random.random([self.n, self.n])*2-1)
        D = np.random.random([self.n, 1])      
        self.A = (0.5*(C + C.transpose())).copy()
        for i in range(self.n):
            suma = 0.0
            for j in range(self.n):
                suma += abs(self.A[i, j]) * (1+np.random.random()*alfa)
            self.A[i, i] = suma
        self.B = D.copy()
        # To check the positive definiteness
        # for i in range(self.n):
        #     print(np.linalg.det(self.A[0:(i+1), 0:(i+1)]))
        
    def zadaj_uklad(self, macierz, wektor):
        self.A = macierz.copy()
        self.B = wektor.copy()

    def wypisz_macierz(self, macierz):
        """Display the given/defined square matrix"""
        m = macierz.shape[0]
        print("  ", end=" ")
        print("----------"*(m))
        for i in range(m):
            for j in macierz[i]:
                print(f"{j:10.5f}", end = " ")
            print(" ")

    def wypisz_macierz_ukladu(self):
        """Display the matrix of the system"""
        self.wypisz_macierz(self.A)
    
    def wypisz_macierze(self, mac1, mac2):
        """Display the defined square matrices
            matrices must have the same no of rows"""
        m = mac1.shape[0]
        k1 = mac1.shape[1]      # no. of columns in 1st matrix
        k2 = mac2.shape[1]      # no. of columns in 2nd matrix
        print(" ", end=" ")
        print("-----------"*(k1 + k2))
        for i in range(m):
            for j in mac1[i]:
                print(f"{j:10.5f}", end = " ")
            print("|", end=" ")
            for j in mac2[i]:
                print(f"{j:10.5f}", end = " ")
            print(" ")
            
    def wypisz_uklad(self):
        """Display the system"""
        self.wypisz_macierze(self.A, self.B)
    
    def norma_macierzy(self, typ, macierz=None):
        """Calculate the norm of given square matrix, takes the parameter typ:
            0 - row norm
            1 - column norm
            2 - euclidean norm"""
        if macierz is None:
            macierz = self.A.copy()
        norma = 0.0
        n = macierz.shape[0]
        if typ == 0:
            for i in range(n):
                suma = 0.0
                for j in range(n):
                    suma += abs(macierz[i, j])
                    if suma > norma:
                        norma = suma
        elif typ == 1:
            for i in range(n):
                suma = 0.0
                for j in range(n):
                    suma += abs(macierz[j, i])
                    if suma > norma:
                        norma = suma
        elif typ == 2:
            suma = 0.0
            for i in range(n):
                for j in range(n):
                    suma += pow(macierz[i,j],2)
            norma = pow(suma, 0.5)
        return norma
    
    def wypisz_normy_macierzy(self, macierz=None):
        """Display three normms of matrix"""
        if macierz is None:
            macierz = self.A.copy()
        print(f"Row Norm: {self.norma_macierzy(0, macierz)}.")
        print(f"Column Norm: {self.norma_macierzy(1, macierz)}.")
        print(f"Euclidean Norm: {self.norma_macierzy(2, macierz)}.")
    
    
    def norma_wektora(self, typ, wektor=None):
        """Calculate the norm of vector, takes the parameter typ:
            0 - row norm
            1 - column norm
            2 - euclidean norm"""
        if wektor is None:
            wektor = self.B.copy()
        norma = 0.0
        n = wektor.shape[0]
        if typ == 0:
            for i in range(n):
                abs_xi = abs(wektor[i, 0])
                if abs_xi > norma:
                    norma = abs_xi
        elif typ == 1:
            for i in range(n):
                norma += abs(wektor[i, 0])
        elif typ == 2:
            suma = 0.0
            for i in range(n):
                suma += pow(wektor[i,0],2)
            norma = pow(suma, 0.5)
        return norma
    
    def wypisz_normy_wektora(self, wektor=None):
        """Display three normms of vector"""
        if wektor is None:
            wektor = self.B.copy()
        print(f"Row Norm: {self.norma_wektora(0, wektor)}.")
        print(f"Column Norm: {self.norma_wektora(1, wektor)}.")
        print(f"Euclidean Norm: {self.norma_wektora(2, wektor)}.")
    
    def norma_roznicy_wektorow(self, typ, wektor1, wektor2):
        """Calculate the norm of difference of two vectors"""
        return self.norma_wektora(typ, wektor1 - wektor2)
        
    def sprawdz_rozwiazanie(self, norma, wektor):
        """Calculate the norm of difference of: the product of matrix A and given vector, and of vector B"""
        odchyl = self.norma_roznicy_wektorow(norma, self.A@wektor, self.B)
        # print(f"Inaccuracy of solution: {odchyl}")
        return odchyl