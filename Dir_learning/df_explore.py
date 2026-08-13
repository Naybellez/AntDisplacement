import pandas
import numpy as np
import ast

from P3_SimDataReTest import df_ReTestResults
#print(df_ReTestResults.head())

print(list(df_ReTestResults))

preds = df_ReTestResults['preds'].copy()
#print("preds len   ",len(preds)) # 358
pr = preds.iloc[0]
pr = ast.literal_eval(pr)
#print(type(pr))
#print(pr[0])


from P3_polarPreds import ppp
# ppp (df, modelname, resolution, num_samples=5, save_location="")
model_names = ['2c2l', '3c2l', '4c3l', '6c3l', '7c3l', '8c3l']
for model_name in model_names:
    df_ReTestResults_xcyl = df_ReTestResults[df_ReTestResults['model_name'] == model_name]
    ppp(df_ReTestResults_xcyl, modelname=model_name, resolution='[452, 144]', save_location=f"C:/Users/frogl/OneDrive/Desktop/p4_plots/{model_name}/")
    ppp(df_ReTestResults_xcyl, modelname=model_name, resolution='[226, 72]', save_location=f"C:/Users/frogl/OneDrive/Desktop/p4_plots/{model_name}/")
    ppp(df_ReTestResults_xcyl, modelname=model_name, resolution='[113, 36]', save_location=f"C:/Users/frogl/OneDrive/Desktop/p4_plots/{model_name}/")
    ppp(df_ReTestResults_xcyl, modelname=model_name, resolution='[57, 18]', save_location=f"C:/Users/frogl/OneDrive/Desktop/p4_plots/{model_name}/")
    ppp(df_ReTestResults_xcyl, modelname=model_name, resolution='[29, 9]', save_location=f"C:/Users/frogl/OneDrive/Desktop/p4_plots/{model_name}/")
