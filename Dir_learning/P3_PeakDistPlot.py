from P3_SimulationData_Combined import df_all_all_everything
import ast
import matplotlib.pyplot as plt
import seaborn as sns 

eg1 = df_all_all_everything[(df_all_all_everything['model_name']=='6c3l')& (df_all_all_everything['resolution']=='[29, 9]')]
eg2 = df_all_all_everything[(df_all_all_everything['model_name']=='6c3l')& (df_all_all_everything['resolution']=='[113, 36]')]
eg3 = df_all_all_everything[(df_all_all_everything['model_name']=='4c3l')& (df_all_all_everything['resolution']=='[226, 72]')]

def get_continuousPalette(lis, pallette="flare"):
    import numpy as np
    # 1. Normalize values to range [0, 1]
    min_val = min(lis)
    max_val = max(lis)
    if max_val == min_val:
        normalized = np.zeros(len(lis))
    else:
        normalized = [(val - min_val) / (max_val - min_val) for val in lis]

    # 2. Convert normalized values to indices for the palette
    # Using 99 indices to allow smooth interpolation across the palette
    indices = np.round(normalized * 99).astype(int)

    n_colors = 8 # Number of colors in the base palette
    indices = np.round(normalized * (n_colors - 1)).astype(int)
    
    # 3. Retrieve colors
    palette = sns.color_palette(pallette, n_colors)
    return np.array(palette).take(indices, axis=0)
    

def plot_argmaxs(eg1):
    #ast.literal_eval(eg1['test_labels'])
    #ast.literal_eval(eg1['test_predict'])
    print(len(eg1))
    #rands = random.randint(1, 10)
    #for row in range(len(eg1)):
    usedf = eg1.iloc[0]
    labs = usedf['test_labels']#.copy()
    preds = usedf['test_predict']#.copy()
    #print("1   ",type(labs))
    labs = ast.literal_eval(labs)#.copy
    preds = ast.literal_eval(preds)#copy()
    #print("2   ",type(labs))
    y = [labs[i] - preds[i] for i in labs]
    #palette = sns.color_palette("flare")
    #palette = get_continuousPalette(y)
    sns.barplot(x=range(len(labs)),y=y,hue=y)
    #.set_axis_labels(x_var="T Labels", y_var="Predictions")
    plt.xlabel("Labels")
    plt.ylabel("Predictions")
    plt.axhline(0, color='k', clip_on=False)
    #plt.scatter(range(len(eg1['test_predisct'])),eg1['test_predict'], c=range(len(eg1['test_predict'])),cmap='viridis')
    plt.show()
        
plot_argmaxs(eg1)
#plot_argmaxs(eg2)
#plot_argmaxs(eg3)