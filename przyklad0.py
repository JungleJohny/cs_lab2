"""Examples of comparison iterative methods"""

import uklad, wykresy1
import iteracjaprosta, iteracjaseidela
import numpy as np

class Przyklad0:

    def __init__(self, wymiar = 100):
        """Constructor"""
        self.n = wymiar       # dimension of the matrix
        self.norma = 0        # the row norm will be used
        
    def porownaj(self, typ):
        if typ == 1:
            # comaparison of the methods: iteruj_roznica and iteruj_twierdzenie
            u1 = uklad.Uklad(wymiar = self.n)
            # draw the system
            u1.losuj_uklad_symetryczny_dodatnio_okreslony()
            # solve the system by simple iteration method
            test1 = iteracjaprosta.IteracjaProsta(ukl = u1)
            test2 = iteracjaprosta.IteracjaProsta(ukl = u1)
            # find matrix D and vector C
            test1.przygotuj()
            test2.przygotuj()
            # display the norms of matrix D
            u1.wypisz_normy_macierzy(macierz = test1.D)
            # run the iterations until the norm of the difference of two consequtive
            # approximations is less than = 0.0000001
            iter1 = test1.iteruj_roznica(
                eps = 1e-7,
                norma = self.norma)
            test1.wypisz_normy()
            niedokl1 = test1.sprawdz_rozwiazanie(self.norma)
            # use the theorem to determine the no. of iterations
            iter2 = test2.iteruj_twierdzenie(
                eps = 1e-7,
                norma = self.norma)
            test2.wypisz_normy()
            niedokl2 = test2.sprawdz_rozwiazanie(self.norma)
            print(f"No. of iterations - iteruj_roznica: {iter1}")
            print(f"Inaccuracy of the solution: {niedokl1}")
            print(f"No. of iterations - iteruj_twierdzenie: {iter2}")
            print(f"Inaccuracy of the solution: {niedokl2}")
        elif typ == 2:
            # comparison of the simple and Seidel iteration methods
            u1 = uklad.Uklad(wymiar = self.n)
            # draw the system
            u1.losuj_uklad_symetryczny_dodatnio_okreslony()
            # solve the system by both iteration methods
            test1 = iteracjaprosta.IteracjaProsta(ukl = u1)
            test3 = iteracjaseidela.IteracjaSeidela(ukl = u1)
            # find matrix D and vector C
            test1.przygotuj()
            test3.przygotuj()
            # display the norms of matrix D
            u1.wypisz_normy_macierzy(macierz = test1.D)
            # simple iteration
            iter1 = test1.iteruj_roznica(
                eps = 1e-16,
                norma = self.norma)
            seria1 = test1.normy.copy()
            test1.wypisz_normy()
            niedokl1 = test1.sprawdz_rozwiazanie(self.norma)
            print(f"No. of iterations - simple iteration: {iter1}")
            print(f"Inaccuracy of the solution: {niedokl1}")
            # iteracja Seidela
            iter3 = test3.iteruj_roznica(
                eps = 1e-16,
                norma = self.norma)
            seria3 = test3.normy.copy()
            test3.wypisz_normy()
            niedokl3 = test3.sprawdz_rozwiazanie(self.norma)
            print(f"No. of iterations - Seidel iteration: {iter3}")
            print(f"Inaccuracy of the solution: {niedokl3}")
            # plots both series of data in one graph
            wykres_test = wykresy1.Wykresy()
            wykres_test.badaj_zbieznosc(
                tytul = "Convergence of iterative methods",
                opis_OY = "Norms of approximations",
                dane1 = seria1,
                opis1 = "Simple Iteration",
                dane2 = seria3,
                opis2 = "Seidel Iteration"
            )
        
    def badaj_zbieznosc(self, typ, iteracje):
        """Convergence/divergence of iterative methods for different matrices"""
        u1 = uklad.Uklad(wymiar = self.n)
        # defines the matrices from the task 3.1
        if typ == 1:
            # matrix A1 - diagonally dominant
            A1 = np.array([
                [0.7, 0.3, 0.2],
                [0.4, 0.9, 0.3],
                [0.0, 0.5, 0.7]])
        elif typ == 2:
            # matrix A2 - symmetric, positive definite
            A1 = np.array([
                [3.0, 0.0, -5.0],
                [0.0, 8.0, 2.0],
                [-5.0, 2.0, 9.0]])               
        elif typ == 3:
            # matrix A3 - none of SC was satisfied here
            A1 = np.array([
                [0.1, 1.0, 0.0],
                [0.5, 0.9, 1.0],
                [2.0, 0.0, 0.3]])
        elif typ == 4:
            # matrix weakly diagonally dominant
            A1 = np.array([
                [10.0, 5.0, 5.0],
                [1.0, 2.001, 1.0],
                [5.0, 5.0, 10.0]])
        elif typ == 5:
            # matrix from the task 3.4
            A1 = np.array([
                [3.0, 2.0, 7.0],
                [1.0, -1.0, 1.0],
                [7.0, 1.0, -4.0]])
        # define vector B1
        B1 = np.array([[1.0, 1.0, 1.0]]).transpose()
        # defines the system with matrix A1 and vector B1
        u1.zadaj_uklad(macierz = A1, wektor = B1)
        u1.wypisz_uklad()
        # solve the system by simple iteration method
        test1 = iteracjaprosta.IteracjaProsta(ukl = u1)
        test2 = iteracjaseidela.IteracjaSeidela(ukl = u1)
        # determine matrix D and vector C
        test1.przygotuj()
        test2.przygotuj()
        # display norms of matrix D
        u1.wypisz_normy_macierzy(macierz = test1.D)
        # simple iteration
        test1.iteruj(
            iteracje = iteracje,
            norma = self.norma)
        seria1 = test1.normy.copy()
        niedokl1 = test1.sprawdz_rozwiazanie(self.norma)
        print(f"Inaccuracy of the solution - simple iteration: {niedokl1}")
        # Seidel iteration
        test2.iteruj(
            iteracje = iteracje,
            norma = self.norma)
        seria2 = test2.normy.copy()
        niedokl2 = test2.sprawdz_rozwiazanie(self.norma)
        print(f"Inaccuracy of the solution - Seidel iteration: {niedokl2}")
        # plots both series of data in one graph
        wykres_test = wykresy1.Wykresy()
        wykres_test.badaj_zbieznosc(
            tytul = "Convergence of iterative methods",
            opis_OY = "Norms of approximations",
            dane1 = seria1,
            opis1 = "Simple Iteration",
            dane2 = seria2,
            opis2 = "Seidel Iteration"
        )