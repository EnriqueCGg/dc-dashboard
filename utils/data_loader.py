import pandas as pd
import numpy as np

def get_yucatan_dc_data():
    # Datos inspirados en el ecosistema tecnológico de Yucatán
    regions = ['Mérida Tech Hub', 'Parque Científico', 'Sky_Data Center']
    data = {
        'Location': regions,
        'PUE_Actual': [1.32, 1.28, 1.45],
        'SLA_Uptime': [99.999, 99.995, 99.98]
    }
    return pd.DataFrame(data)