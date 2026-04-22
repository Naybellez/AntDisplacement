import numpy as np
import pandas as pd

allTrim = "csv/RealAnts_ALL_TRIM.csv"

trimdf = pd.read_csv(allTrim)

conditions = trimdf['Condition'].unique()
print(conditions)

for cond in conditions:
    newdf = trimdf[trimdf['Condition']== cond]
    # outdf.to_excel(f"csv/StatsLikeCornelia{nest}_{condition}_thetatest.xlsx", index=False)
    newdf.to_excel(f"csv/AllTrim_{cond}.xlsx")