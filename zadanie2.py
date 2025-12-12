"""Comparison of approximating methods -- approximation of a root of nonlinear equation"""

import wielomian, wykresy2
import bisekcja, sieczne, styczne # bisection, secant and tangent methods are imp

class Zadanie2:
  
    def __init__(self):
        """Constructor of class"""
        # choice of the interval
        # the polynomial a0+a1*x+a2*x^2+a3*x^3 is defined by its coefficients a0, a1, a2, a3 (a0 free coefficient)
        self.wsp = [0.0, 0.0, 0.0, 0.0]
        self.f = wielomian.Wielomian(self.wsp)
        # defining the ends of interval
        self.a = 0.0
        self.b = 0.0
        # defining the parameters of experiment
        self.n = 40
        self.epsilon = 1.0e-7
    
    def porownaj(self, war_stopu):
        """Method comparing approximating methods for nonlinear equation,
            parameter "war_stopu" defines the stopping criterion:
            0 - algorithm runs indicated no. of iterations
            1 - iterations are stopped when the difference between two consequitive approximations is small enough"""
        # bisection method

        # secant method

        # tangent method

        # illustration of the convergence of the methods on the graph

        
    def warunki_zbieznosci(self):
        """Method illustrating the convergence conditions"""
        wykres1 = wykresy2.Wykresy()
        wykres1.wykres_wielomianow(
            f = self.f,
            a = self.a,
            b = self.b,
            opis = "Convergence conditions")        