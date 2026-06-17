import scipy
import numpy as np
from AT_plots import rel2Nest
import copy

N1_offrott = [-1.921793859,
-2.676212617,
2.390407379,
1.881019206,
-0.173369677,
-1.999126407,
2.192012336,
1.869193375,
0.789797449,
2.736703651,
-2.61024742,
-2.627714795,
2.912626555,
2.406755167,
-1.407474761,
1.849496046,
1.043532952,
-2.743248167,
1.941765587,
-2.632809771,
-1.155341253,
2.658589064,
-2.872243134,
-1.741655054,
2.61209596,
-2.48548674,
0.224621441,
-3.046441816,
-0.89273787,
0.717551874,
-2.526112765,
2.263708784,
0.604886148,
-3.001476974,
-1.831997581,
2.596211868,
-2.290920876,
-2.096132851,
-2.246720702,
-2.996698435,
0.490947881,
-2.502608824,
2.124027714,
-2.760399166,
-2.289223141,
-2.684545762,
1.748833797,
2.83914867,
]

N2_unf3 = [-2.041437829,
-3.057733336,
0.112449801,
-2.383622123,
2.711836375,
-2.192810315,
1.853676253,
-2.806701563,
2.227422776,
-2.396365342,
1.690114075,
-1.193460811,
-1.054079739,
-2.257782967,
-1.576721555,
-2.370947971,
2.350232127,
2.533295922,
-1.017068295,
1.685010333,
1.901563878,
3.023069142,
-0.465516845,
2.730102167,
-2.261923917,
-1.49612538,
-2.763020321,
1.775621461,
1.305237759,
-1.432453006,
-2.451350806,
-3.114763539,
0.502312215,
0.515936493,
3.108339627,
2.144169064,
-1.846950958,
-0.087854481,
2.503308137,
-1.29226681,
1.423865631,
-1.635651271,
2.031564353,
1.765218971,
-1.907128846,
0.639651921,
1.444587602,
-3.08237747,
2.515011554,
-0.640021102,
-0.688074017,
-2.969335615,
-2.881673858,
1.628876016,
1.246545125,
-2.988135142,
-1.028055143,
-2.764129071,
1.571057312,
-1.263589126,
1.923212705,
1.579688021,
]
#print(FinalPointRel2Nest[0])

print('1222')
"""print(scipy.stats.circmean(N2_unf3)) # 3.107862823230428
print(np.rad2deg(scipy.stats.circmean(N2_unf3))) # 178.06742307671615
print(rel2Nest(np.rad2deg(scipy.stats.circmean(N2_unf3)))) # 1.9325769232838468"""
#print(20-rel2Nest(np.rad2deg(scipy.stats.circmean(N2_unf3)))) # Wrong  18.067423076716153
#print(rel2Nest(np.rad2deg(scipy.stats.circmean(N2_unf3)))- 20) # -18.067423076716153

#print(rel2Nest(20-np.rad2deg(scipy.stats.circmean(N2_unf3)))) # -21.932576923283847

print(rel2Nest(np.rad2deg(scipy.stats.circmean(N2_unf3))))
offset = 22.5 #20

print(rel2Nest(np.rad2deg(scipy.stats.circmean(N2_unf3))-offset)) # -21.932576923283847
#print(rel2Nest(np.rad2deg(scipy.stats.circmean(N2_unf3)))-offset)
print(rel2Nest(np.rad2deg(scipy.stats.circmean(N2_unf3))+offset))
#print(rel2Nest(np.rad2deg(scipy.stats.circmean(N2_unf3)))+offset)

N2_unf3_offset = []
offsetrad = np.deg2rad(22.5)
for val in N2_unf3:
    N2_unf3_offset.append(
        val-offsetrad)
print(rel2Nest(np.rad2deg(scipy.stats.circmean(N2_unf3_offset))))
print("1222 end")

#print(rel2Nest(20-np.rad2deg(np.mean(N2_unf3)))) # wrong 149.86589979025507
"""


N2_unf3_offset = []

for val in N2_unf3:
    N2_unf3_offset.append(np.deg2rad(np.rad2deg(val)-20))

print("offset taken at each individual entry")
print(scipy.stats.circmean(N2_unf3_offset)) # 2.758796972831562
print(np.rad2deg(scipy.stats.circmean(N2_unf3_offset))) # 158.06742307671615
print(rel2Nest(np.rad2deg(scipy.stats.circmean(N2_unf3_offset)))) # 21.932576923283847


print("240423")

for skip in range(len(N2_unf3)):
    newlist = []
    test_n2_unf3 = copy.deepcopy(N2_unf3)
    test_n2_unf3.pop(skip)
    for ant in test_n2_unf3:
        newlist.append(np.deg2rad(np.rad2deg(ant)-20))
    print(rel2Nest(np.rad2deg(scipy.stats.circmean(newlist))))"""