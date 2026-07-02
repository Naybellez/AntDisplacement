# writing own rayleigh test
# following code layed out in matlbab library circstat
# https://github.com/circstat/circstat-matlab/blob/master/circ_rtest.m

from AntTrack.workingout.ArtPath_statfns import new_circR
import numpy as np

def rayleigh(alpha, w=None, d=0):
    r = new_circR(alpha) # Mean resultant vector  (Consequences of grouped data for testing for departure from circular uniformity  Rosalind K. Humphreys1 & Graeme D. Ruxton 2017)
    n = len(alpha)
    #% compute Rayleigh's R (equ. 27.1)
    R = n*r
    # compute Rayleigh's z (equ. 27.2)
    z = R**2 / n
    # compute p value using approxation in Zar, p. 617
    pval = np.exp(np.sqrt(1+4*n+4*(n**2-R**2))-(1+2*n))
    #print('New P : ', np.exp(np.sqrt(1+4*n+4*(n**2-R**2))-(1+2*n)))
    # outdated version:
    
    # compute the p value using an approximation from Fisher, p. 70
    """pval = np.exp(-z)
    if n < 50:
        pval = pval * (1 + (2*z - z**2) / (4*n) - (24*z - 132*z**2 + 76*z**3 - 9*z**4) / (288*n**2))
    print('Old P: ', pval)"""
    return pval, r