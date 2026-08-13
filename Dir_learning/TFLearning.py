import torch
import pickle 
from modelManagment import choose_model


import wandb
import date
import time 
import numpy as np

import torch
from torch.utils.data import DataLoader
from torchvision.models import resnet18


import Simulation_settings as SS
from modelCardsP3Direction import get_lin_lay
from functions import  ImageProcessor
from modelManagment import choose_model,choose_scheduler
from dataPreProcessingP3Direction import get_data
from dataloaderP3Direction import IDSWDataSetLoader3
from fns4wandb import set_lossfn, getAcc_fromdict
from loopsP3Direction import test_loop_batch, train_val_batch
from fileManagment import save2csv, save2json
from plotting import learning_curve, accuracy_curve
from plottingP3Direction import plot_confusion



dirPath = "D:/4c3l/"
filename = "P1R2_4c3l_60E_1e-44c3l_[226, 72]_0.0001_56.pkl"
model_name = filename[5:8]
res = filename[23:31]
seed= filename[38:42]
# load in pkl
#loaded_model = torch.load(dirPath+filename)
#print(loaded_model)
model = choose_model("4c3l", lin_lay=133760, dropout=0.2).to('cpu')

#with open(dirPath+filename, 'rb') as f:
#model_pkl = pickle.load(f)#.to('cpu') # torch.load(f, weights_only=True)#

with open(dirPath + filename, 'rb') as f:
    model_pkl = torch.load(dirPath + filename, map_location=lambda storage, loc: storage, weights_only=False)
model.load_state_dict(model_pkl['model.state_dict'])


print(model)

# remove model head
# replace with one more appropriate for direction leaning
def run_go(GPU):
    if GPU == 0:
        device = "cuda:0" if torch.cuda.is_available() else "cpu"
    elif GPU == 1:
        device = "cuda:1" is torch.cuda.is_available() else "cpu"

for model_idx, model_card in enumerate(SS.modelcard):
    model_name = model_card['model']
    model_index = model_card['idx']
    dropout = model_card['dropout'] 
    
    for res_idx, resolution_card in enumerate(SS.resolutioncard):
        resolution = resolution_card['resolution']
        lin_lay = get_lin_lay(model_card, resolution) # returns the value of the expected size for input to fully connected layer
    
        loss_type = 'MSE'
        loss_fn = SS.loss_type
        batch = SS.batch_size 
        seed = []

        # SIMULATION SET OFF PRINTS # SIMULATION SET OFF PRINTS # SIMULATION SET OFF PRINTS # SIMULATION SET OFF PRINTS 
        print('Model: ', str(model_name), f" idx: {model_idx} / {len(SS.model_cards)}")
        print('resolution: ', str(resolution), f" idx: {res_idx} / {len(SS.resolution_cards)}")
        print('seed: ', str(seed))
        print('loss function: ', str(loss_type))
        print('Batch size: ', SS.batch_size)
        print('Training epochs: ', SS.epochs)
        print(SS.device)
        run_start_time = time.process_time()
        print('start time: ',run_start_time)

        #epochs = config['epochs'] #40

        IP = ImageProcessor(SS.device)


        # SELECTING THE MODEL BASED ON MODEL_NAME
        if model_name == 'resnet18':
            model = resnet18(weights=None, num_classes =360).to(SS.device)
            model_index = 100
        else:
            model = choose_model(model_name, lin_lay, dropout, SS.output_lin_lay).to(SS.device)

        # filename = "P1R2_4c3l_60E_1e-44c3l_[226, 72]_0.0001_56.pkl"
        dir_pkl = dirPath+filePath
        pkl_name = f"P1R2_{model_name}_60E_1e-4{model_name}_0.0001_{seed}.pkl"#f"{model_type}_{optimmy}_{Var_WB_sched}_150E_{resolution}_seed{seed}"#_{resolution}_0.001_0_{seed}_CrossEntropy
        with open(dir_pkl+pkl_name, 'rb') as f:
            model_pkl = pickle.load(f)
        model.load_state_dict(model_pkl['model.state_dict'])
        # remove final FC layer
        model = torch.nn.Sequential(*list(model.linear_1.children())[:-2])
        # replace final FC layer
        model = nn.Sequential(model, nn.Linear(100, 360), nn.Softmax(dim=0))
        
                
        # DATALOADING # DATALOADING # DATALOADING # DATALOADING # DATALOADING # DATALOADING # DATALOADING # DATALOADING 
        x_train, _, x_val, _, x_test, y_test = get_data(seed, SS.data_path)
        av_lum = IP.new_luminance(x_train)
        train = (x_train, resolution, av_lum, model_name, config.half_ciprange, config.std_dev, batch)

        test_ds= IDSWDataSetLoader3(x_test, resolution,av_lum,model_name, config.half_ciprange, config.std_dev, SS.device)
        test = DataLoader(test_ds, batch_size=config.batch_size, shuffle=True, drop_last=True) #, num_workers=2

        # set optimizer
        optimizer = torch.optim.Adam(model.parameters(),lr=config.learning_rate)
        #scheduler = choose_scheduler(save_dict, optimizer)

        # Tell simualtion manager (WANDB) how frequently to log progress
        wandb.watch(model, loss_fn, log='all', log_freq=2, idx = model_index)

        # CREATE UNIQUE SIMULATION RUN NAME 
        loop_run_name = f"{save_dict['Run']}_{resolution}_{config.learning_rate}_{SS.scheduler_value}_{seed}_{loss_type}"

        # TRAINING # TRAINING # TRAINING # TRAINING # TRAINING # TRAINING # TRAINING # TRAINING # TRAINING # TRAINING # TRAINING # TRAINING 
        model, save_dict = train_val_batch(model, train, x_val, save_dict, config.learning_rate, loss_fn,epochs, config.batch_size, optimizer, SS.scheduler_value, SS.device, config)

        # TESTING # TESTING # TESTING # TESTING # TESTING # TESTING # TESTING # TESTING # TESTING # TESTING # TESTING # TESTING 
        test_acc, test_predict_list, y_test = test_loop_batch(model,test, loss_fn, config.batch_size, SS.device,config, runname=loop_run_name, save_loc = save_dict['save_location']) #model, model_name, X, Y, res, pad, loss_fn, device, num_classes=11
        test_predict_numerical = [p.item() for p in test_predict_list]
        y_test_numerical = [y.item() for y in y_test]

        # PRINTING AND SAVING # PRINTING AND SAVING # PRINTING AND SAVING # PRINTING AND SAVING # PRINTING AND SAVING # PRINTING AND SAVING 
        wandb.log({'test_predict': test_predict_list})
        wandb.log({'test_labels': list(y_test)})
        save_dict.update({'test_acc': test_acc})
        save_dict.update({'test_predict': test_predict_list})
        save_dict.update({'test_labels': list(y_test)})
        # print accuracies for each stage
        print(' \n Train Acc: ', save_dict['t_accuracy_list'][-1])
        print(' \n Val Acc: ', save_dict['v_accuracy_list'][-1])
        print(' \n Test Acc: ', test_acc)


        # PLOTTING # PLOTTING # PLOTTING # PLOTTING # PLOTTING # PLOTTING # PLOTTING # PLOTTING # PLOTTING # PLOTTING # PLOTTING 
        # unpack accuracies for plotting
        t_acc = save_dict['t_accuracy_list'] # Training
        tbase_acc, tMSE, tMAE, t_peakdist = getAcc_fromdict(t_acc)
        
        v_acc = save_dict['v_accuracy_list'] # Validation
        vbase_acc, vMSE, vMAE, v_peakdist = getAcc_fromdict(v_acc)

        # plotting
        learning_curve(save_dict['t_loss_list'], save_dict['v_loss_list'], save_location=save_dict['save_location'],run_name=loop_run_name)
        
        accuracy_curve(tbase_acc, vbase_acc ,save_location=save_dict['save_location'],run_name="Basic"+loop_run_name)
        accuracy_curve(tMSE, vMSE ,save_location=save_dict['save_location'],run_name="MSE"+loop_run_name)
        accuracy_curve(tMAE, vMAE ,save_location=save_dict['save_location'],run_name="MAE"+loop_run_name)
        accuracy_curve(t_peakdist, v_peakdist ,save_location=save_dict['save_location'],run_name="PeakDist"+loop_run_name)

        plot_confusion(predictions= test_predict_numerical, actual= y_test_numerical, title = "Test Confusion matrix", run_name = loop_run_name,save_location =save_dict['save_location'])
        
        # SAVING # SAVING # SAVING # SAVING # SAVING # SAVING # SAVING # SAVING 
        save_dict.update({'run time': (time.process_time() - run_start_time)})
        
        _save_location = save_dict['save_location']
        title = save_dict['Run']
        save2json(save_dict, loop_run_name, _save_location)
        save2csv(save_dict, title, _save_location)

        torch.save(model.state_dict(), f"{SS.save_location}{loop_run_name}.pkl")
        torch.cuda.empty_cache()
