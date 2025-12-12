"""Example of application of approximate methods -- root of nonlinear equation"""

import wielomian, wykresy2
import bisekcja, sieczne, styczne

class Przyklad1:
  
    def __init__(self, typ):
        """Constructor of the class"""
        # choice of the interval
        if typ == 1:
            # create the polynomial 7x^3 + 3x^2 - 6x + 3
            self.wsp = [3.0, -6.0, 3.0, 7.0]
            # define the ends of interval
            self.a = -5.0
            self.b = 5.0
        # shortening the interval
        elif typ == 2:
            self.wsp = [3.0, -6.0, 3.0, 7.0]
            self.a = -2.0
            self.b = -1.0
        # more than one solution, conditions 2 and 3 not satisfied
        elif typ == 3:
            self.wsp = [0.0, 1.0, 0.0, -1.0]
            self.a = -1.99
            self.b = 2.1
        # no of the conditions of convergence is satisfied
        elif typ == 4:
            self.wsp = [2.0, -1.0, 0.0, 1.0]
            self.a = -0.5
            self.b = 2.0
        self.f = wielomian.Wielomian(self.wsp)
        # define the parameters of experiment (no. of iterations and eps, for two different approaches of stopping condition)
        self.n = 40
        self.epsilon = 1.0e-7
    
    def porownaj(self, war_stopu):
        """Method comparing the approximate methods,
            parameter "war_stopu" determines the stopping criterion:
            0 - the given no. of iterations is done
            1 - iterations are stopped after two consequtive approximations are close enough"""
        # bisection method
        print("Bisection Method")
        test1 = bisekcja.Bisekcja(
            wiel = self.f,
            lewy_kp = self.a,
            prawy_kp = self.b)
        if (war_stopu == 0):
            ans1 = test1.iteruj(iteracje = self.n, wyswietlaj = 1)
        else:
            ans1 = test1.iteruj_roznica(eps = self.epsilon, wyswietlaj = 1)
        if ans1 > 0:
            test1.sprawdz_rozwiazanie()
        # secant method
        print("-"*30)
        print("Secant Method")
        test2 = sieczne.Sieczne(
            wiel = self.f,
            lewy_kp = self.a,
            prawy_kp = self.b)
        if (war_stopu == 0):
            ans2 = test2.iteruj(iteracje = self.n, wyswietlaj = 1)
        else:
            ans2 = test2.iteruj_roznica(eps = self.epsilon, wyswietlaj = 1)
        if ans2 > 0:
            test2.sprawdz_rozwiazanie()
        # tangent method
        print("-"*30)
        print("Tangent Method")
        test3 = styczne.Styczne(
            wiel = self.f,
            lewy_kp = self.a,
            prawy_kp = self.b)
        if (war_stopu == 0):
            ans3 = test3.iteruj(iteracje = self.n, wyswietlaj = 1)
        else:
            ans3 = test3.iteruj_roznica(eps = self.epsilon, wyswietlaj = 1)
        if ans3 > 0:
            test3.sprawdz_rozwiazanie()
        # illustration of the convergence of the methods on the graph
        wykres = wykresy2.Wykresy()
        # checking whether the methods of secants and tangents were applied
        if ans2 == 0:
            test2.x = []
        if ans3 == 0:
            test3.x = []
        wykres.badaj_zbieznosc(
            tytul = "Approximating Methods",
            opis_OY = "Approximations of solution",
            dane1 = test1.x,
            opis1 = "Bisection Method",
            dane2 = test2.x,
            opis2 = "Secant Method",
            dane3 = test3.x,
            opis3 = "Tangent Method"
        )
        
    def warunki_zbieznosci(self):
        """Method illustrating the convergence conditions"""
        wykres1 = wykresy2.Wykresy()
        wykres1.wykres_wielomianow(
            f = self.f,
            a = self.a,
            b = self.b,
            opis = "Convergence conditions")        