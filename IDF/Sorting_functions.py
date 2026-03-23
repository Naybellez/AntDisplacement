import matplotlib.pyplot as plt

def print_outliers(orderedPickles, picklePath="C:/Users/frogl/LecunBackup_repo/AntvisBackup/IDF/"):
    import pickle
    print("")
    devients = []
    for i in range(len(orderedPickles)):
        with open(picklePath+orderedPickles[i], 'rb') as f:
            if i >=5:
                print("Location: ", i+2)
            else:
                print("Location:", i+1)
            Rolls = pickle.load(f)
            print(get_Outliers(Rolls))
            devients.append(get_Outliers(Rolls))
    return devients


def get_Outliers(sortedlocation, show=False, setval=False):
    results = []
    mins = []
    x = 1.3e7
    for i in sortedlocation['outs']:
        all = []
        results.append(i[1])
        for j in i[1]:
            all.append(j[1])
        mins.append(min(all))
    print(len(mins))
    if show:
        plt.plot(mins)
        plt.show()
        if setval:
            x = float(input("What Y value seporates outliers? (include e7)"))

    devient = []
    for idx, i in enumerate(mins):
        #print("All i's: ",i)
        if i > x:
            print("i > x : ",i)
            devient.append((idx, i))
    return devient



