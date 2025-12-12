from matplotlib import pyplot as plt
import scipy.optimize as sco
import numpy as np

class Wykresy:

    def __init__(self, n = None):
        """Constructor"""
        self.n = n              # no. of data

    def funkcja_potegowa(self, x, a, b):
        return a*np.power(x, b)

    def badaj_zbieznosc(
        self, tytul, opis_OY, dane1, opis1,
        dane2 = None, opis2 = None, dane3 = None, opis3 = None
    ):
        """Graph of one, two or three series of data
            - first series - red, second - blue, third - green
            - nazwa - description on OY axis"""
        # create the graph
        plt.figure(facecolor = "white")
        seria1 = plt.plot(dane1, "ro")
        plt.title(tytul)
        dane_max = max(dane1)
        dane_min = min(dane1)
        if dane2 is not None:
            dane_max = max(dane_max, max(dane2))
            dane_min = min(dane_min, min(dane2))
            seria2 = plt.plot(dane2, "bo")
        if dane3 is not None:
            dane_max = max(dane_max, max(dane3))
            dane_min = min(dane_min, min(dane3))
            seria3 = plt.plot(dane3, "go")
        delta = 0.05*(dane_max-dane_min)
        y_min = dane_min - delta
        y_max = dane_max + delta
        plt.ylim(y_min, y_max)
        plt.xlabel("Number of iteration")
        plt.ylabel(opis_OY)
        plt.margins(0.1)
        local = "upper right"
        if dane3 is None:
            if dane2 is None:
                plt.legend(seria1, [opis1], loc = local)
            else:
                plt.legend(seria1 + seria2, [opis1, opis2], loc = local)
        else:
            plt.legend(seria1 + seria2 + seria3, [opis1, opis2, opis3], loc = local)
        plt.grid(True)
        plt.show()

    def badaj_zlozonosc(self, rozmiary, czasy, nazwa):
        """Graph of one series of data and the fitted power curve"""
        # fitting the power curve to the experimental data
        pars = sco.curve_fit(
            f = self.funkcja_potegowa,
            xdata = rozmiary,
            ydata = czasy,
            p0 = [0, 0]
        )[0]
        # define the table of arguments to create smooth curve
        x = np.arange(rozmiary[-1])
        # calculate the values of regression curve
        czasy_teoretyczne = self.funkcja_potegowa(x, *pars)
        # create the graph
        opis_linii = "Regression curve"
        plt.figure(facecolor = "white")
        seria1 = plt.plot(rozmiary, czasy, "ro")
        seria2 = plt.plot(x, czasy_teoretyczne, "b-") 
        plt.title("Computational complexity of the algorithm")
        plt.xlim(0, 1.05*max(rozmiary))
        plt.ylim(0, 1.05*max(max(czasy[0]), max(czasy[1])))
        plt.xlabel("Dimension of the problem")
        plt.ylabel("Average time")
        plt.margins(0.1)
        plt.legend(seria1 + seria2, [nazwa, opis_linii], loc = "upper left")
        plt.grid(True)
        plt.show()
        zlozonosc = pars[1]
        print(f"Computational complexity of the algorithm: {zlozonosc}")

    def porownaj_algorytmy(self, rozmiary, czasy, nazwa1, nazwa2):
        """Graph of two series of data
            - nazwa1, nazwa2 - names of algorithms
            - first series - red, 
            - second series - blue"""
        plt.figure(facecolor = "white")
        seria1 = plt.plot(rozmiary, czasy[0], "ro")
        seria2 = plt.plot(rozmiary, czasy[1], "bo")
        plt.title("Comparison of the algorithms")
        plt.xlim(0, 1.05*max(rozmiary))
        plt.ylim(0, 1.05*max(max(czasy)))
        plt.xlabel("Dimension of the problem")
        plt.ylabel("Average time")
        plt.margins(0.1)
        plt.legend(seria1 + seria2, [nazwa1, nazwa2], loc = "upper left")
        plt.grid(True)
        plt.show()