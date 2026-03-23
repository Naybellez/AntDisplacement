import os
import torch
from modelCardsP3Direction import Cards, return_card

device = "cuda:0" if torch.cuda.is_available() else "cpu"

save_location  = "/its/home/nn268/antvis/antvis/optics/res_big_loop_saves/models/p3/testing/"
data_path = "/its/home/nn268/antvis/antvis/optics/NC_IDSW/"

gitHASH = " 32d139c134ef0530871dc082bae2923877f71936"

model_name = '6c3l'
epochs = 300
tv = [452, 144]
learning_rate = 1e-4
seeds = [42, 7, 56, 23, 22, 69]
batchsize = 64
half_ciprange = 22 # (roughly half of 45)
std_dev = 7

output_lin_lay = 360 ###### Output labels for direction prediction specifically. 

loss_fn = ['MSE']
optim = ["adam"]
scheduler_value = "NoSched"

projectNAME = f"RealThing__{model_name}_300E_1e-4_ADAM_Eighths_{tv}"

full_path = save_location+projectNAME+"/"+model_name+"/"
if not os.path.exists(full_path):
    os.makedirs(full_path)
save_location = full_path


cards = Cards()
modelcards = cards.modelcards
if model_name!= 'resnet18':
    modelcard = return_card(modelcards, key='name', targetValue=model_name)
    print(modelcard)
    
resolutioncards = cards.resolutioncards
resolutioncard = return_card(resolutioncards, key ='resolution', targetValue=tv)