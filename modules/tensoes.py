"""Rotinas puras de Resistência dos Materiais e estado plano de tensões."""
import numpy as np

def tensoes_portico(N, V, M, A, I, y, b=None, Q=None, h=None):
    A, I = float(A), float(I)
    if A <= 0 or I <= 0: raise ValueError("A e I devem ser positivos.")
    sigma_x = float(N)/A - float(M)*float(y)/I
    if Q is not None and b is not None:
        if float(b) <= 0: raise ValueError("b deve ser positivo.")
        tau = float(V)*float(Q)/(I*float(b))
    elif h is not None and b is not None:
        if float(h) <= 0 or float(b) <= 0: raise ValueError("b e h devem ser positivos.")
        if abs(float(y)) > float(h)/2: raise ValueError("O ponto y está fora da seção retangular.")
        tau = 3*float(V)/(2*A)*(1-4*float(y)**2/float(h)**2)
    else: tau = 0.0
    return sigma_x, 0.0, tau

def transformar_tensoes(sigma_x, sigma_y, tau_xy, theta):
    t=np.radians(2*float(theta)); m=(sigma_x+sigma_y)/2; d=(sigma_x-sigma_y)/2
    return m+d*np.cos(t)+tau_xy*np.sin(t), m-d*np.cos(t)-tau_xy*np.sin(t), -d*np.sin(t)+tau_xy*np.cos(t)

def tensoes_principais(sigma_x, sigma_y, tau_xy):
    m=(sigma_x+sigma_y)/2; r=float(np.hypot((sigma_x-sigma_y)/2,tau_xy))
    theta=float(.5*np.degrees(np.arctan2(2*tau_xy,sigma_x-sigma_y)))
    return m+r,m-r,r,theta
