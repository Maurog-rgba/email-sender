import pandas as pd
import json

class Scripts:
    # Load json data
    def load_data(self, file_name):
        with open(f'json/{file_name}') as f:
            data = json.load(f)
        return data
    
    # Load excel data
    def load_excel(self, file_name):
        data = pd.read_excel(f'excel/{file_name}')
        return data
    
    # Load csv data
    def load_csv(self, file_name):
        data = pd.read_csv(f'csv/{file_name}')
        return data
    
    # Json to excel
    def json_to_excel(self, json_data, file_name):
        df = pd.DataFrame(json_data)
        df.to_excel(f'excel/{file_name}', index=False)
        return df
    
    # Json to csv
    def json_to_csv(self, json_data, file_name):
        df = pd.DataFrame(json_data)
        df.to_csv(f'csv/{file_name}', index=False)
        return df
    
    # Excel to json
    def excel_to_json(self, file_name):
        data = pd.read_excel(f'excel/{file_name}')
        return data.to_dict(orient='records')

    # Excel to csv
    def excel_to_csv(self, file_name):
        data = pd.read_excel(f'excel/{file_name}')
        data.to_csv(f'csv/{file_name}', index=False)
        return data
  
    # Csv to json
    def csv_to_json(self, file_name):
        data = pd.read_csv(f'csv/{file_name}')
        return data.to_dict(orient='records')
    
    # Csv to excel
    def csv_to_excel(self, file_name):
        data = pd.read_csv(f'csv/{file_name}')
        data.to_excel(f'excel/{file_name}', index=False)
        return data
