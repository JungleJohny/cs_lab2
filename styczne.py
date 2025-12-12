"""Class running the tangent method"""
""" tangent = styczne """

from typing import List

class Styczne:
  
    def __init__(self, wiel, lewy_kp, prawy_kp):
        """Constructor of a problem"""
        self.funkcja = wiel                    # function f(x)
        # calculate the derivatives     # derivative = pochodna
        self.pochodna1 = self.funkcja.pochodna()
        self.pochodna2 = self.pochodna1.pochodna()
        self.a = lewy_kp                       # left end of interval
        self.b = prawy_kp                      # right end of interval
        self.x : List = []                     # list of approximations
        self.kmax = 10000                      # maximal number of iterations
    
    def iteruj(self, iteracje, wyswietlaj = 0):
        """Method running the indicated number of iterations ("iteracje");
            additional parameter "wyswietlaj" allows to display the consectuive approximations; 
            function returns the last approximation or 0, if the method can't be applied"""
        # reset list
        self.x = []
        # identification of the fixed-end of the interval - calculation of the values of 2nd derivatives
        wart_poch2_a = self.pochodna2.wartosc(self.a)
        wart_poch2_b = self.pochodna2.wartosc(self.b)
        # the values at the ends of the current interval
        wart_a = self.funkcja.wartosc(self.a)
        wart_b = self.funkcja.wartosc(self.b)
        # checking which of the points is the fixed-end point (denote it c)
        # initial point - denote it x_akt
        if wart_a * wart_poch2_a > 0:
            x_akt = self.a
        elif wart_b * wart_poch2_b > 0:
            x_akt = self.b
        else:
            print("The method cannot be applied.")
            return 0
        # appending the initial point to the list
        self.x.append(x_akt)
        # display the initial approximation
        if wyswietlaj == 1:
            print(f"0. \t {x_akt}")
        for k in range(iteracje):
            # calculating the values of function and the derivative at the point x_akt
            wart_x = self.funkcja.wartosc(x_akt)
            poch_x = self.pochodna1.wartosc(x_akt)
            if poch_x == 0:
                print("The method cannot be applied.")
                return 0
            x_akt -= wart_x / poch_x 
            self.x.append(x_akt)
            if wyswietlaj == 1:
                print(f"{k+1}. \t {x_akt}")
        return x_akt
    
    def iteruj_roznica(self, eps, wyswietlaj = 0):
        """Method running the iteration until the difference between 
            the last two approximations does not exceed "eps"; 
            the additional parameter "wyswietlaj" allows to display the consequtive approximations;
            function returns the number of iterations"""
        # reset list
        self.x = []
        # identification of the fixed-end of the interval - calculation of the values of 2nd derivatives
        wart_poch2_a = self.pochodna2.wartosc(self.a)
        wart_poch2_b = self.pochodna2.wartosc(self.b)
        # the values at the ends of the current interval
        wart_a = self.funkcja.wartosc(self.a)
        wart_b = self.funkcja.wartosc(self.b)
        # checking which of the points is the fixed-end point (denote it c)
        # initial point - denote it x_akt
        if wart_a * wart_poch2_a > 0:
            x_akt = self.a
        elif wart_b * wart_poch2_b > 0:
            x_akt = self.b
        else:
           print("The method cannot be applied.")
           return 0
        # appending the initial point to the list
        self.x.append(x_akt)
        k = 0
        # display the initial approximation
        if wyswietlaj == 1:
            print(f"{k}. \t {x_akt}")
        roznica = 100.0
        while roznica > eps:
            k += 1
            # calculating the values of function and the derivative at the point x_akt
            wart_x = self.funkcja.wartosc(x_akt)
            poch_x = self.pochodna1.wartosc(x_akt)
            if poch_x == 0:
                print("The method cannot be applied.")
                return 0
            x_akt -= wart_x / poch_x 
            self.x.append(x_akt)
            if wyswietlaj == 1:
                print(f"{k}. \t {x_akt}")
            roznica = abs(self.x[-1] - self.x[-2])
            # if the maximal number of iterations is exceeded, then break
            if k == self.kmax:
                print("The maximal number of iterations is exceeded.")
                break
        return k
    
    def sprawdz_rozwiazanie(self):
        """Method checking inaccuracy of the solution"""
        niedokl = abs(self.funkcja.wartosc(self.x[-1]))
        print(f"Inaccuracy of solution: {niedokl}")
        return niedokl