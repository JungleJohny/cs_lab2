"""Class running the bisection method"""

from typing import List

class Bisekcja:
  
    def __init__(self, wiel, lewy_kp, prawy_kp):
        """Constructor of a problem"""
        self.funkcja = wiel                    # function f(x)
        self.a = lewy_kp                       # left end of interval
        self.b = prawy_kp                      # right end of interval
        self.x : List = []                     # list of approximations
        self.kmax = 10000                      # maximal number of iterations
    
    def iteruj(self, iteracje, wyswietlaj = 0):
        """Method running the indicated number of iterations ("iteracje");
            additional parameter "wyswietlaj" allows to display
            the consectuive approximations; function returns the last approximation"""
        lewy_kp = self.a            # left end of current interval
        prawy_kp = self.b           # right end of current interval
        # reset list
        self.x = []
        # calculating the values at the end of current interval
        wart_lewy = self.funkcja.wartosc(lewy_kp)
        wart_prawy = self.funkcja.wartosc(prawy_kp)
        srodek = (lewy_kp+prawy_kp) / 2.0
        # appending the initial point to the list (initial point is the middle of the interval)
        self.x.append(srodek)
        # display the initial approximation
        if wyswietlaj == 1:
            print(f"0. \t {srodek}")
        for k in range(iteracje):
            # calculating value
            wart_srodek = self.funkcja.wartosc(srodek)
            if wart_lewy * wart_srodek > 0:
                lewy_kp = srodek
                wart_lewy = wart_srodek
                srodek = (srodek+prawy_kp) / 2.0
                self.x.append(srodek)
            elif wart_prawy * wart_srodek > 0:
                prawy_kp = srodek
                wart_prawy = wart_srodek
                srodek = (srodek + lewy_kp) / 2.0
                self.x.append(srodek)
            else:
                # if the solution is in the middle of interval, then break
                break
            if wyswietlaj == 1:
                print(f"{k+1}. \t {srodek}")
        return srodek
    
    def iteruj_roznica(self, eps, wyswietlaj = 0):
        """Method running the iteration until the difference between 
            the last two approximations does not exceed "eps"; 
            the additional parameter "wyswietlaj" allows to display the consequtive approximations;
            function returns the number of iterations"""
        lewy_kp = self.a            # left end of current interval
        prawy_kp = self.b           # right end of current interval
        # reset list
        self.x = []
        # calculating the values at the end of current interval
        wart_lewy = self.funkcja.wartosc(lewy_kp)
        wart_prawy = self.funkcja.wartosc(prawy_kp)
        srodek = (lewy_kp+prawy_kp) / 2.0
        # appending the initial point to the list (initial point is the middle of the interval)
        self.x.append(srodek)
        k = 0
        # display the initial approximation
        if wyswietlaj == 1:
            print(f"{k}. \t {srodek}")
        roznica = 100.0
        while roznica > eps:
            k += 1
            # calculating the value
            wart_srodek = self.funkcja.wartosc(srodek)
            if wart_lewy * wart_srodek > 0:
                lewy_kp = srodek
                wart_lewy = wart_srodek
                srodek = (srodek+prawy_kp) / 2.0
                self.x.append(srodek)
            elif wart_prawy * wart_srodek > 0:
                prawy_kp = srodek
                wart_prawy = wart_srodek
                srodek = (srodek + lewy_kp) / 2.0
                self.x.append(srodek)
            else:
                # if the solution is in the middle of interval, then break
                break
            if wyswietlaj == 1:
                print(f"{k}. \t {srodek}")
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