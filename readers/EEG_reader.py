import mne
import numpy as np
import os
import pandas as pd

def find_vhdr(folder):
    vhdr_files = []
    if not os.path.exists(folder):
        return vhdr_files
    for i in os.listdir(folder):
        if i.endswith('.vhdr'):
            vhdr_files.append(i)
    return vhdr_files

# groups перемещаем в main.py

def read_eeg_data(data_path, groups):
    group_data = {}
    group_stimuli = {}
    
    raw = mne.io.read_raw_brainvision(data_path, preload=True)
    events, event_dict = mne.events_from_annotations(raw)
    
    for group_name, labels in groups.items():
        all_epochs = []
        all_stimuli = []
        
        for label in labels:
            if label in event_dict:
                event_id_value = event_dict[label]
                epochs = mne.Epochs(raw, events, event_id={label: event_id_value},
                                    tmin=0, tmax=1.0, baseline=None, preload=True)
                
                if len(epochs) > 0:
                    epoch_data = epochs.get_data()
                    all_epochs.append(epoch_data)
                    all_stimuli.extend([label] * len(epochs))
        
        if all_epochs:
            group_data[group_name] = np.vstack(all_epochs)
            group_stimuli[group_name] = all_stimuli
        else:
            group_data[group_name] = np.array([])
            group_stimuli[group_name] = []
    
    return group_data, group_stimuli, event_dict

def save_to_svx(group_data, group_stimuli, output_file, target, filename):
    all_data = []
    
    for group_name in target:
        if group_name in group_data and group_data[group_name].size > 0:
            data = group_data[group_name]
            stimuli_names = group_stimuli[group_name]
            
            n_epochs, n_channels, n_times = data.shape
            
            for channel_idx in range(n_channels):
                channel_name = f"Channel_{channel_idx + 1}"
                
                for epoch_idx in range(n_epochs):
                    row_data = {
                        'filename': filename,
                        'channel': channel_name,
                        'stimulus': stimuli_names[epoch_idx]
                    }
                    
                    for time_idx in range(n_times):
                        row_data[f't_{time_idx}'] = data[epoch_idx, channel_idx, time_idx]
                    
                    all_data.append(row_data)
    
    if all_data:
        df = pd.DataFrame(all_data)
        
        if os.path.exists(output_file):
            df.to_csv(output_file, mode='a', header=False, index=False, sep='\t', float_format='%.6f')
        else:
            df.to_csv(output_file, mode='w', header=True, index=False, sep='\t', float_format='%.6f')