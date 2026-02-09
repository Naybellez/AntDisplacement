# Checking function versions

def loop_batch(model, data, loss_fn, batch_size, sample,random_value,epoch,loop_run_name, save_dict, device, optimizer =None, scheduler= None, train =True):	# Train and Val loops. Default is train
    # this is the function from 3c2l batcj file - this model did learn over 30% 
    model = model
    total_samples = len(data)
    if train:
        model.train()
        where ='tra'
        #lr_ls = []
    else:
        model.eval()   # 
        where = 'val'

    predict_list = []
    total_count = 0
    num_correct = 0
    current_loss = 0
    labels =[]

    
    for i, batch in enumerate(data,0):
        x_batch, y_batch = batch

        if sample == True:
            IP = ImageProcessor(device) #img, scale:int, save_dict;dict, epoch:int, where:str
            i = IP.view(x_batch[random_value],1, loop_run_name, save_dict, epoch, where)
            sample= False

        prediction = model.forward(x_batch)
        loss = loss_fn(prediction, y_batch)
        
        #print('loop batch 4')
        #!nvidia-smi

        if train:
            optimizer.zero_grad()
            loss.backward()
            optimizer.step()

        [predict_list.append(pred.argmax()) for pred in prediction]#.argmax())
        [labels.append(y.argmax()) for y in y_batch]
        
        
        for i in range(len(y_batch)-1):

            if y_batch[i].argmax() == prediction[i].argmax():
                num_correct +=1

        total_count+= batch_size
        current_loss += loss.item()


    if scheduler and scheduler >0:
        scheduler.step()

    if train:
        return current_loss, predict_list, y_batch, num_correct, model, optimizer #, lr_ls
    else:
        return current_loss, predict_list, y_batch, num_correct