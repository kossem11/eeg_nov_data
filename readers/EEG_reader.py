import mne
import matplotlib.pyplot as plt
import numpy as np
import os

#folder = 'data/raw_data'
def find_vhdr(folder):
    vhdr_files =[]

    if not os.path.exists(folder):
        print(f"Папка {folder} не существует!")
        return vhdr_files
    
    for i in os.listdir(folder):
        if i.endswith('.vhdr'):
            vhdr_files.append(i)

    return vhdr_files

groups = {
    'group1': ['Stimulus/S  6', 'Stimulus/S  7', 'Stimulus/S  8', 'Stimulus/S  9'],
    'group2': ['Stimulus/S 11', 'Stimulus/S 21', 'Stimulus/S 31', 'Stimulus/S 41', 'Stimulus/S 51'],
    'group3': ['Stimulus/S 14', 'Stimulus/S 15', 'Stimulus/S 16', 'Stimulus/S 17', 
               'Stimulus/S 24', 'Stimulus/S 25', 'Stimulus/S 26', 'Stimulus/S 27',
               'Stimulus/S 34', 'Stimulus/S 35', 'Stimulus/S 36', 'Stimulus/S 37',
               'Stimulus/S 44', 'Stimulus/S 45', 'Stimulus/S 46', 'Stimulus/S 47',
               'Stimulus/S 54', 'Stimulus/S 55', 'Stimulus/S 56', 'Stimulus/S 57'],
    'group4': ['Stimulus/S114', 'Stimulus/S115', 'Stimulus/S116', 'Stimulus/S117',
               'Stimulus/S124', 'Stimulus/S125', 'Stimulus/S126', 'Stimulus/S127',
               'Stimulus/S134', 'Stimulus/S135', 'Stimulus/S136', 'Stimulus/S137',
               'Stimulus/S144', 'Stimulus/S145', 'Stimulus/S146', 'Stimulus/S147',
               'Stimulus/S154', 'Stimulus/S155', 'Stimulus/S156', 'Stimulus/S157']
}

def read_eeg_data(data_path, groups):
    group_data = {}
    
    raw = mne.io.read_raw_brainvision(data_path, preload=True)
    events, event_dict = mne.events_from_annotations(raw)
    
    for group_name, labels in groups.items():
        all_epochs = []
        
        for label in labels:
            if label in event_dict:
                event_id_value = event_dict[label]
                epochs = mne.Epochs(raw, events, event_id={label: event_id_value},
                                    tmin=0, tmax=1.0, baseline=None, preload=True)
                
                if len(epochs) > 0:
                    epoch_data = epochs.get_data()
                    all_epochs.append(epoch_data)
        
        if all_epochs:
            group_data[group_name] = np.vstack(all_epochs)
        else:
            group_data[group_name] = np.array([])
    
    return group_data, event_dict

def process_eeg_data(data_path, groups):
    group_data, event_dict = read_eeg_data(data_path, groups)
    return group_data, event_dict

#['group1', 'group2', 'group3']
def save_to_svx(group_data, output_file, target):
    with open(output_file, 'w') as f:
        for group_name in target:
            if group_name in group_data and group_data[group_name].size > 0:
                data = group_data[group_name]
                f.write(f"#{group_name}\n")
                
                for epoch_idx in range(data.shape[0]):
                    for channel_idx in range(data.shape[1]):
                        for time_idx in range(data.shape[2]):
                            f.write(f"{data[epoch_idx, channel_idx, time_idx]:.6f} ")
                        f.write("\n")
                    f.write("\n")
                f.write("\n")

vhdr_files = find_vhdr('data/raw_data')
for ifile in vhdr_files:
    s = 'data/raw_data/'+ str(ifile)
    group_data = read_eeg_data(s,groups=groups)[0]
    save_to_svx(group_data=group_data,output_file='data/preprocesed/first.svx', target=['group1', 'group2', 'group3'])