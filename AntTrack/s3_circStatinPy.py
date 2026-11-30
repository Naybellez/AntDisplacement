# This file holds python copies of matlab functions
# most are copies from the MAtLab Library CircStat
# I do not claim these as my own creations.

import numpy as np


def new_circR(alpha, w=None, d=0, dim=0):
    """
    alpha : sample of angles in radians
    w : number of incidences if data binned. 
    d : spacing of bin centers 
    dim : compute along this dimension. we want the first non-zero element

    this function is not going to be used on binned data

    https://github.com/circstat/circstat-matlab/blob/master/circ_r.m
    """
    
    if w is None:
        w = np.ones_like(alpha)
    w = np.array(w)
    k = np.exp(1j*alpha) # different variation  of exp? - math, math & cmath
    r = np.sum(np.multiply(w, k), axis=dim) # weighted sum of cos & sin of angles.
    # obtain length
    #r = np.single(abs(r)) / sum(w, axis=dim)
    r = abs(r) / np.sum(w, axis=dim)
    
    # if bin spacing - apply coorection factor to correct for bias in estimation of r
    if d != 0:
        c = d/2/np.sin(d/2)
        r = c*r
    return r


def circ_CI(alpha, xi = 0.05):
    """
    This function is a python copy of the MatLab package circstat
    This copy assumes NO binned data 

    https://github.com/circstat/circstat-matlab/blob/master/circ_confmean.m

    P. Berens, CircStat: A Matlab Toolbox for Circular Statistics, Journal of Statistical Software, Volume 31, Issue 10, 2009 http://www.jstatsoft.org/v31/i10
    """
    import scipy.stats

    w = np.ones_like(alpha)
    d = 0
    dim = 1
    
    # compute variables for conf. lim
    r = new_circR(alpha)
    #print("CI")
    #print(f"circ resultant vector length (r)    :       {r}")
    n = sum(w)
    n = n
    #print(f"n    {n}")
    R = n * r
    #print(f"R   {R}")
    #c_lb, c_ub = scipy.stats.chi2.support((1-xi), 1)
    c2 = scipy.stats.chi2.ppf((1-xi), df=1)

    #print(f"c2        {c2}")
   
    # check for resultant vector length and select appropriate formula


    if r < 0.9 and r > np.sqrt(c2/2/n):
        t =  np.sqrt((2*n*(2*R**2 - n*c2))/(4*n-c2)) # equ. 26.24
    elif r >= 0.9:
        t = np.sqrt(n**2 - (n**2 - R**2) * np.exp(c2/n))
    else:
        t = np.nan
        print("WARNING  requirements for confidence levels not met.")

    #print(f"r > sqrt(c2/2/n) : {r > np.sqrt(c2/2/n)}        threshold: {np.sqrt(c2/2/n)}")
    #print(f"r >= 0.9 : {r >= 0.9}")
    #print(f"t (before arccos) : {t}")
    #print(f" t/R  {t/R}")

    t = np.arccos(t / R)
    #print(f"after arccos    {t}")

    return t

