from PerformancePlots_fncs import get_samples
from P3_SimulationData_Combined import df_all_all_everything

import pandas as pd

#print(df_all_all_everything['Run'].iloc[0])
sample_pkls = []

samples = get_samples(df_all_all_everything)
#print(samples[0])
# 2c2l_3_1e-4_ADAM_300E[452, 144]_[452, 144]_0.0001_NoSched_348_MSE.pkl
allres = [[452, 144],[226, 72],[113, 36],[57, 18],[29, 9]]
for sample in samples:

    model_name = sample[:4]

    #for allR in allres:
    #    if str(allR) in sample:
    #        res = allR
    import re
    import numpy as np
    res = np.unique(re.findall(r"\[(.*?)\]", sample))
    #print(f"RES RES RES:           {res}")

    #epochs = sample[18:21]
    import re
    #print(sample[-12:])
    seed = int(re.search(r'\d+', sample[-12:]).group())
    #seed = sample[-12:]
    #print(f"seed potential   {seed}")
    pklPath = f"saves/{res}/{model_name}/{model_name}_300E_1e-4_ADAM_{res}_{res}_0.0001_NoSched_{seed}_MSE.pkl"
    sample_pkls.append(pklPath)

    #print(f"pkl path    {pklPath}")
    sample = "somefile_[226, 72]_v2.png"
    print(re.findall(r"\[.*?\]", sample))


print(sample_pkls)