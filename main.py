import sys
import os
from readers.EEG_reader import find_vhdr, read_eeg_data, save_to_svx

# Конфигурация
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

def main():
    print("Starting EEG data processing...")
    os.makedirs('/app/data/preprocesed', exist_ok=True)
    
    vhdr_files = find_vhdr('/app/data/raw_data')
    print(f"Found {len(vhdr_files)} VHDR files")
    
    if not vhdr_files:
        print("No VHDR files found in /app/data/raw_data")
        return
    

    for i, ifile in enumerate(vhdr_files):
        print(f"Processing file {i+1}/{len(vhdr_files)}: {ifile}")
        file_path = '/app/data/raw_data/' + str(ifile)
        
        try:
            group_data, group_stimuli, event_dict = read_eeg_data(file_path, groups=groups)
            save_to_svx(group_data=group_data, 
                       group_stimuli=group_stimuli, 
                       output_file='/app/data/preprocesed/first.csv', 
                       target=['group1', 'group2', 'group3'],
                       filename=ifile,
                       mode='a')
            
            print(f"Successfully processed {ifile}")
            
        except Exception as e:
            print(f"Error processing file {ifile}: {str(e)}")
            continue
    
    print("EEG data processing completed!")

if __name__ == "__main__":
    main()
