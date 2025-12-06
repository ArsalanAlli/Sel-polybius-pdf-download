import pandas as pd
import os

def save_to_excel(name, data):
    df = pd.DataFrame(data)
    file_name = name
    current_directory = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(current_directory, file_name)

    if os.path.exists(file_path):
        df.to_csv(file_path, mode= 'a', index= False, header= False, encoding="utf-8-sig")
        print("Data Appended Successfully")


    else:
        df.to_csv(file_path, index=False, encoding="utf-8-sig")
        print("Created new File Successfully")