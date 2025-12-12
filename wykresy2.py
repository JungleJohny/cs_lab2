"""Class for plots"""

from matplotlib import pyplot as plt
import numpy as np

class Wykresy:

    def __init__(self, n = 2000):
        """Constuctor"""
        self.n = n              # size of data

    def badaj_zbieznosc(
        self, tytul, opis_OY, dane1, opis1,
        dane2 = None, opis2 = None, dane3 = None, opis3 = None
    ):
        """Graph of one, two or three series of data
            - the first - red, the second - blue, the thirs - green
            - caption - description on Y-axis"""
        # creating the graph
        plt.figure(facecolor = "white")
        seria1 = plt.plot(dane1, "ro")
        plt.title(tytul)
        # if there is no data, nothing to plot, then no graph is displayed
        if len(dane1) < 2:
            return 0
        dane_max = max(dane1)
        dane_min = min(dane1)
        if dane2:
            dane_max = max(dane_max, max(dane2))
            dane_min = min(dane_min, min(dane2))
            seria2 = plt.plot(dane2, "bo")
        if dane3:
            dane_max = max(dane_max, max(dane3))
            dane_min = min(dane_min, min(dane3))
            seria3 = plt.plot(dane3, "go")
        delta = 0.05*(dane_max-dane_min)
        y_min = dane_min - delta
        y_max = dane_max + delta
        plt.ylim(y_min, y_max)
        plt.xlabel("No. of iteration")
        plt.ylabel(opis_OY)
        plt.margins(0.1)
        local = "upper right"
        if not dane3:
            if not dane2:
                plt.legend(seria1, [opis1], loc = local)
            else:
                plt.legend(seria1 + seria2, [opis1, opis2], loc = local)
        elif not dane2:
            plt.legend(seria1 + seria3, [opis1, opis3], loc = local)
        else:
            plt.legend(seria1 + seria2 + seria3, [opis1, opis2, opis3], loc = local)
        plt.grid(True)
        plt.show()
        
    def wykres_wielomianow(self, f, a, b, opis):
        """Method plotting the graph of polynomial and its derivatives
            in the indicated interval [a, b]"""
        # create tables of arguments so that the curve is smooth
        # if the interval is empty (a=b) - no graph is produced
        if a == b:
            return 0
        else:
            x = np.arange(a, b, 1.0*(b-a)/self.n)
        # calculating derivatives
        poch = f.pochodna()
        druga_poch = poch.pochodna()
        # calculating values
        y0 = f.wartosc(x)
        y1 = poch.wartosc(x)
        y2 = druga_poch.wartosc(x)
        # plotting graph
        plt.figure(facecolor = "white")
        seria1 = plt.plot(x, y0, "r-")
        seria2 = plt.plot(x, y1, "g-")
        seria3 = plt.plot(x, y2, "b-")
        plt.title(opis)
        # determining the range on x-axis
        delta = abs(b-a)*0.05
        plt.xlim(a-delta, b+delta)
        # determining the range on y-axis
        f_min = min(min(y0), min(y1), min(y2))
        f_max = max(max(y0), max(y1), max(y2))
        delta = 0.05*(f_max-f_min)
        y_min = f_min - delta
        y_max = f_max + delta
        plt.ylim(y_min, y_max)
        plt.xlabel("x")
        plt.ylabel("y")
        plt.margins(0.1)
        plt.legend(seria1+seria2+seria3, ["f(x)", "f'(x)", "f''(x)"], loc = "upper left")
        plt.grid(True)
        plt.show()