"""Convergence of iterative methods"""

import przyklad0, przyklad1, zadanie
#zadanie1, zadanie2

def testy(typ):
    if typ == 1:    
        # comparison of the methods iteruj_roznica and iteruj_twierdzenie, i.e. when the stopping criterion is based on the distance of the last two approximations or on the inequality from the theorem
        test1 = przyklad0.Przyklad0(wymiar = 50)
        test1.porownaj(1)
    elif typ == 2:
        # comparison of the methods of simple iteration and Seidel iteration
        test2 = przyklad0.Przyklad0(wymiar = 100)
        test2.porownaj(2)
    elif typ == 3:
        # convergence/divergence of iterative methods
        test3 = przyklad0.Przyklad0(wymiar = 3)
        test3.badaj_zbieznosc(typ = 1, iteracje = 100)
    elif typ == 4:
        # realisation of exemplary task - checking the influence of the length of the initial vector
        # on the convergence of simple iteration method
        # first do the test - choose 2 exemplary values of parameters
        test4 = zadanie.Zadanie()
        test4.testy()
    elif typ == 5:
        # realisation of exemplary task - checking the influence of the length of the initial vector
        # on the convergence of simple iteration method
        # run the experiment
        test5 = zadanie.Zadanie()
        test5.badaj_zbieznosc(epsilon = 1e-10)
    elif typ == 6:
        # comparison of the methods: bisection, secant and tangent
        # at the beginning a wider interval should be chosen
        test1 = przyklad1.Przyklad1(typ = 1)
        test1.warunki_zbieznosci()
        test1.porownaj(war_stopu = 1)
    elif typ == 7:
        # here is the place for your solution
        pass
    
if __name__ == '__main__':
    testy(6)