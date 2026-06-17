# Chi Sqaured on number of ants that headed within +-45 degrees of the nest
import pickle
import numpy as np

"""
I suggest to start with nest +/- 90 degrees and test if the proportions of ants in the nestward half differ between the 3 conditions. And then go from there..
"""

with open('FinalHeadingsDict_Shared.pkl', 'rb') as f:
    ConditionsSharedD = pickle.load(f)

with open('FinalHeadingsDict_OR1.pkl', 'rb') as f:
    ConditionsOR1D = pickle.load(f)

with open('FinalHeadingsDict_Distant.pkl', 'rb') as f:
    conditionsDistantD = pickle.load(f)

#print(conditionsDistantD)

# start with conditions distant
NN_unf1 = conditionsDistantD['NewNest Unfamiliar ZV']
NN_unf1 = [np.rad2deg(i) for i in NN_unf1]
NN_unf2 = conditionsDistantD['NewNest Unfamiliar ZV 2']
NN_unf2 = [np.rad2deg(i) for i in NN_unf2]
NN_unf3 = conditionsDistantD['NewNest Unfamiliar ZV 3']
NN_unf3 = [np.rad2deg(i) for i in NN_unf3]
NN_unfFV = conditionsDistantD['NewNest Unfamiliar FV']
NN_unfFV = [np.rad2deg(i) for i in NN_unfFV]

# On route 1
NN_OR1B = ConditionsOR1D['NewNest On-route 1B ZV']
NN_OR1B = [np.rad2deg(i) for i in NN_OR1B]
NN_OR1 = ConditionsOR1D['NewNest On-route 1 ZV']
NN_OR1 = [np.rad2deg(i) for i in NN_OR1]
NN_OR1C = ConditionsOR1D['NewNest Route 0m ZV']
NN_OR1C = [np.rad2deg(i) for i in NN_OR1C]

# Common Releases
#print(ConditionsSharedD)
WIG_OR1 = ConditionsSharedD['Wigwam On-route 1 ZV']
WIG_OR1 = [np.rad2deg(i) for i in WIG_OR1]
WIG_OFFR1 = ConditionsSharedD['Wigwam Off-route 1 ZV']
WIG_OFFR1 = [np.rad2deg(i) for i in WIG_OFFR1]
NN_OFFR1 = ConditionsSharedD['NewNest Off-route 1 ZV']
NN_OFFR1 = [np.rad2deg(i) for i in NN_OFFR1]
WIG_OR2 = ConditionsSharedD['Wigwam On-route 2 ZV']
WIG_OR2 = [np.rad2deg(i) for i in WIG_OR2]
NN_OR2 = ConditionsSharedD['NewNest On-route 2 ZV']
NN_OR2 = [np.rad2deg(i) for i in NN_OR2]
WIG_unfFV = ConditionsSharedD['Wigwam Unfamiliar FV']
WIG_unfFV = [np.rad2deg(i) for i in WIG_unfFV]
WIG_unfZV = ConditionsSharedD['Wigwam Unfamiliar ZV']
WIG_unfZV = [np.rad2deg(i) for i in WIG_unfZV]

#print(NN_unf3)
from scipy.stats import chisquare
def count_ants2nest(headingsList, nestname, conditioname):
    head2nest = 0
    nothead2nest = 0
    for i in headingsList:
        print(i)
        if (abs(i) >= 135 and abs(i) <= 180): # 135 225     270 =0, 270-45= 225,  270 +45 = 315
            head2nest +=1
        else:
            nothead2nest +=1
    print(nestname, conditioname)
    print(f"Number of ants headed +-45 degrees of the nest =   {head2nest}")
    print(f"Number of ants NOT heading home  {nothead2nest}")
    return head2nest, nothead2nest



#print(chi2_contingency(conditionsDistantD))

# Distant Rleeases 
NN_unf1_homing, notNN_unf1_homing = count_ants2nest(NN_unf1, "Nest 2", "Distant 1 ZV")
NN_unf2_homing, notNN_unf2_homing = count_ants2nest(NN_unf2, "Nest 2", "Distant 2 ZV")
NN_unf3_homing, notNN_unf3_homing = count_ants2nest(NN_unf3, "Nest 2", "Distant 3 ZV")
NN_unfFV_homing, notNN_unfFV_homing = count_ants2nest(NN_unfFV, "Nest 2", "Distant 1 FV")


# On Route Releases
NN_NN_OR1B_homing, notNN_NN_OR1B_homing = count_ants2nest(NN_OR1B, "Nest 2", "Distant 1 ZV")
NN_NN_OR1_homing, notNN_NN_OR1_homing = count_ants2nest(NN_OR1, "Nest 2", "Distant 2 ZV")
NN_NN_OR1C_homing, notNN_NN_OR1C_homing = count_ants2nest(NN_OR1C, "Nest 2", "Distant 3 ZV")
OR1_homing = [NN_NN_OR1B_homing,NN_NN_OR1_homing,NN_NN_OR1C_homing]

# Common Releases
WIG_OR1_homing, notWIG_OR1_homing = count_ants2nest(WIG_OR1, "Nest 1", "OnRoute1")
WIG_OFFR1_homing, notWIG_OFFR1_homing = count_ants2nest(WIG_OFFR1, "Nest 1", "OffRoute1")
NN_OFFR1_homing, notNN_OFFR1_homing = count_ants2nest(NN_OFFR1, "Nest 2", "OffRoute1")
WIG_OR2_homing, notWIG_OR2_homing = count_ants2nest(WIG_OR2, "Nest 1", "OnRoute2")
NN_OR2_homing, notNN_OR2_homing = count_ants2nest(NN_OR2, "Nest 2", "OnRoute2")
WIG_unfFV_homing, notWIG_unfFV_homing = count_ants2nest(WIG_unfFV, "Nest 1", "Distant FV")
WIG_unfZV_homing, notWIG_unfZV_homing = count_ants2nest(WIG_unfZV, "Nest 1", "Distant ZV")



N_homing = [NN_NN_OR1B_homing, WIG_OR1_homing, NN_NN_OR1_homing, NN_NN_OR1C_homing, WIG_OFFR1_homing, NN_OFFR1_homing,  WIG_OR2_homing, NN_OR2_homing]#,WIG_unfFV_homing,WIG_unfZV_homing]
N_nothoming = [notNN_NN_OR1B_homing, notWIG_OR1_homing, notNN_NN_OR1_homing, notNN_NN_OR1C_homing, notWIG_OFFR1_homing, notNN_OFFR1_homing, notWIG_OR2_homing, notNN_OR2_homing]#notWIG_OR2_homing,notWIG_unfFV_homing,notWIG_unfZV_homing]

print(len(N_homing))
print(len(N_nothoming))

distant_homing =    [WIG_unfZV_homing, NN_unf1_homing, NN_unf2_homing,NN_unf3_homing,WIG_unfFV_homing,NN_unfFV_homing]
notdistant_homing = [notWIG_unfZV_homing, notNN_unf1_homing, notNN_unf2_homing, notNN_unf3_homing, notWIG_unfFV_homing, notNN_unfFV_homing]
#print("Nest2 Distant releases ",chisquare(distant_homing))
#print("Nest2 OnRoute releases ",chisquare(OR1_homing))
#print("Nest 1 and 2 Common Releases", chisquare(Common_homing))


def plot_antCounts(releases:list, homingList, notHomingList, title):
    import matplotlib.pyplot as plt
    print(len(releases))
    print(len(homingList))
    print(len(notHomingList))
    heading_counts = {'homing':np.array(homingList),
                  'other': np.array(notHomingList)}
    
    fig, ax = plt.subplots()
    bottom = np.zeros(len(homingList))

    for dir, homing_count in heading_counts.items():
        p = ax.bar(releases, homing_count, width=0.6, label=dir, bottom=bottom)
        bottom += homing_count

        ax.bar_label(p, label_type='center')
    ax.legend()
    plt.title(title)
    plt.savefig(f'{title}.png', )
    plt.show()

releaseNames = ["N2 OR1 3.25", "N1 OR1", "N2 OR1", "N2 OR1 11", "N1 OffR1", "N2 OffR1", "N1 OR2", "N2 OR2"]
plot_antCounts(releaseNames,N_homing,N_nothoming, title="Both Nests. Releases Near The Nests.")

"""
releases = ("OnRoute1","OffRoute1","OnRoute2","Distant FV","Distant ZV")
heading_counts = {'homing':np.array(N1_homing),
                  'other': np.array(N1_nothoming)}
fig, ax = plt.subplots()
bottom = np.zeros(5)

for dir, homing_count in heading_counts.items():
    p = ax.bar(releases, homing_count, width=0.6, label=dir, bottom=bottom)
    bottom += homing_count

    ax.bar_label(p, label_type='center')
ax.legend()
plt.show()"""
#plt.plot(N1_homing)
#plt.show()