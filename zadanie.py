"""Example - investigation of convergence of simple iteration in dependence on
    the chosen initial vector"""

import uklad, wykresy1
import iteracjaprosta
import numpy as np

class Zadanie:

    def __init__(self, sk = 1):
        """Constructor determining the scale of norm of initial vector"""
        self.skala = sk       # scale parameter
        self.n = 100          # dimension of the matrix
        self.norma = 1        # declaration of using the column norm
        self.k = 5            # no. of measurements for a single value of parameter
        
    def testy(self):
        """Initial tests"""
        # run two testing experiments for vectors with different norms
        # define a system of equations
        u1 = uklad.Uklad(wymiar = self.n)
        # draw the system
        u1.losuj_uklad_symetryczny_dodatnio_okreslony()
        # solve the system by simple iteration method
        test1 = iteracjaprosta.IteracjaProsta(ukl = u1)
        # determine matrix D and vector C
        test1.przygotuj()
        # display the norms of matrix D
        u1.wypisz_normy_macierzy(macierz = test1.D)
        # draw the initial vector
        wek = np.random.random([self.n, 1])
        # calculate the norm of this vector
        norma_wek = u1.norma_wektora(typ = self.norma, wektor = wek)
        # scaling of the drawn vector and define 2 vectors with different norms
        sk1 = pow(10, 3)/norma_wek
        wek1 = wek.copy()*sk1
        norma_wek1 = u1.norma_wektora(typ = self.norma, wektor = wek1)
        sk2 = pow(10, -3)/norma_wek
        wek2 = wek.copy()*sk2
        norma_wek2 = u1.norma_wektora(typ = self.norma, wektor = wek2)
        # run the iterations until the norm of the difference of two consequtive
        # approximations is less than eps = 0.0000001
        iter1 = test1.iteruj_roznica(
            eps = 1e-10,
            norma = self.norma,
            wyswietlaj = 0,
            X0 = wek1)
        seria1 = test1.normy.copy()
        niedokl1 = test1.sprawdz_rozwiazanie(self.norma)
        iter2 = test1.iteruj_roznica(
            eps = 1e-10,
            norma = self.norma,
            wyswietlaj = 0,
            X0 = wek2)
        seria2 = test1.normy.copy()
        niedokl2 = test1.sprawdz_rozwiazanie(self.norma)
        print(f"No. of iterations for the vector of norm {norma_wek1}: {iter1}")
        print(f"Inaccuracy of the solution: {niedokl1}")
        print(f"No. of iterations for the vector of norm {norma_wek2}: {iter2}")
        print(f"Inaccuracy of the solution: {niedokl2}")
        wykres_test = wykresy1.Wykresy()
        wykres_test.badaj_zbieznosc(
            tytul = "Convergence of the norms for initial vectors differing in norm",
            opis_OY = "Norms of approximations",
            dane1 = seria1,
            opis1 = "||X0|| = 1000",
            dane2 = seria2,
            opis2 = "||X0|| = 0.001"
        )
        
    def badaj_zbieznosc(self, epsilon = 1e-7):
        """Investigate the convergence of simple iteration"""
        # determine the set of parameters
        # change them in the logarithmic scale
        param = [1e-9, 1e-7, 1e-5, 1e-3, 0.1, 10, 1e3, 1e5, 1e7, 1e9]
        # determine the system of equations
        u1 = uklad.Uklad(wymiar = self.n)
        # for each value of parameter run k tests
        # and display the values of chosen characteristics of the experiment
        sr_liczba_iteracji = []
        sr_norma_macierzy = []
        sr_norma_X0 = []
        sr_niedokladnosc = []
        for sk in param:
            norma_macierzy = 0.0
            liczba_iteracji = 0.0
            norma_X0 = 0.0
            niedokladnosc = 0.0
            iteracje = 0
            while iteracje < self.k:
                # draw the system
                u1.losuj_uklad_symetryczny_dodatnio_okreslony()
                # solve the system by simple iteration method
                test1 = iteracjaprosta.IteracjaProsta(ukl = u1)
                # determine matrix D and vector C
                test1.przygotuj()
                # calculate the norm of matrix D
                norma_D = u1.norma_macierzy(
                        typ = self.norma,
                        macierz = test1.D
                    )
                # draw the initial vector
                wek = np.random.random([self.n, 1])
                # calculate the norm of this vector
                norma_wek = u1.norma_wektora(typ = self.norma, wektor = wek)
                # scaling of the drawn vector
                wek *= sk/norma_wek
                norma_wek = u1.norma_wektora(typ = self.norma, wektor = wek)
                # runs the iterations until the norm of the difference of two consequtive
                # approximations is less than defined eps
                iter = test1.iteruj_roznica(
                    eps = epsilon,
                    norma = self.norma,
                    wyswietlaj = 0,
                    X0 = wek)
                niedokl = test1.sprawdz_rozwiazanie(norma = self.norma)
                if iter == 0:
                    # if the iteration couldn't be run
                    # the measurement should be repeated
                    continue
                else:
                    # if the experiment was done
                    # the characteristics are noted in vectors
                    norma_macierzy += norma_D
                    norma_X0 += norma_wek
                    niedokladnosc += niedokl
                    liczba_iteracji += iter
                    iteracje += 1
            # calculate the average values of characteristics
            sr_norma_macierzy.append(norma_macierzy/self.k)
            sr_norma_X0.append(norma_X0/self.k)
            sr_liczba_iteracji.append(liczba_iteracji/self.k)
            sr_niedokladnosc.append(niedokladnosc/self.k)
        # display the average values of characteristics
        print("||X0|| \t \t ||D|| \t     Iterations   Inaccuracy")
        print("------"*9)
        for i in range(len(param)):
            wyniki = f"{sr_norma_X0[i]:.2e} \t"
            wyniki += f"{sr_norma_macierzy[i]:.6f} \t"
            wyniki += f"{sr_liczba_iteracji[i]:.2f} \t"
            wyniki += f"{sr_niedokladnosc[i]:.6e} \n"
            print(wyniki)
            