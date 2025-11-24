import mne
import matplotlib.pyplot as plt
import numpy as np

file_path = 'data/antisaccade_open_closed_eyes_OCD_ava1209.edf_1_HC_corr_prepro.vhdr'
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

class eegData:
    def __init__(self, data_path, name):
        self.group_data = {}
        self.name = name

        raw = mne.io.read_raw_brainvision(data_path, preload=True)
        events, event_dict = mne.events_from_annotations(raw)
        
        print("Доступные метки в файле:")
        for key, value in event_dict.items():
            print(f"  '{key}': {value}")
        
        for group_name, labels in groups.items():
            all_epochs = []
            found_labels = []
            
            for label in labels:
                if label in event_dict:
                    event_id_value = event_dict[label]
                    print(f"Найдена метка '{label}' с ID {event_id_value}")
                    
                    epochs = mne.Epochs(raw, events, event_id={label: event_id_value},
                                        tmin=0, tmax=1.0, baseline=None, preload=True)
                    
                    if len(epochs) > 0:
                        epoch_data = epochs.get_data()
                        all_epochs.append(epoch_data)
                        found_labels.append(label)
                        print(f"  Добавлено {len(epochs)} эпох для метки {label}")
                    else:
                        print(f"  Предупреждение: для метки {label} найдено 0 эпох")
                else:
                    print(f"  Метка '{label}' не найдена в данных")
            
            if all_epochs:
                self.group_data[group_name] = np.vstack(all_epochs)
                print(f"Группа {group_name}: объединено {len(found_labels)} меток, всего {self.group_data[group_name].shape[0]} эпох")
            else:
                self.group_data[group_name] = np.array([])
                print(f"Группа {group_name}: нет данных - ни одна метка не найдена")

    def debug_data(self, event_dict):
        # Отладочная информация о доступных метках
        print("Доступные метки в файле:")
        for key, value in event_dict.items():
            print(f"  '{key}': {value}")

    def final_data(self, group_data):
        # Итоговая информация
        print("\nИтоговая статистика:")
        for group_name, data in self.group_data.items():
            if data.size > 0:
                print(f"  Группа {group_name}: {data.shape} (эпохи × каналы × временные точки)")
            else:
                print(f"  Группа {group_name}: НЕТ ДАННЫХ")

#dd = eegData(file_path, "a")
#print("\n" + "="*50)
#for group_name in groups.keys():
#    if group_name in dd.group_data and dd.group_data[group_name].size > 0:
#        print(f"\nДанные {group_name}:")
#        print(f"Форма: {dd.group_data[group_name].shape}")
#        print(f"Пример данных (первые 5 эпох, первый канал): {dd.group_data[group_name][:5, 0, :5] if len(dd.group_data[group_name]) >= 5 else 'мало данных'}")
#    else:
#        print(f"\n{group_name}: НЕТ ДАННЫХ")