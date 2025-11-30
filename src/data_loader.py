import pandas as pd
import numpy as np
import datetime

# Global variable to hold our cumulative data
# In a real app, this would be a SQL database connection
df_global = pd.DataFrame(columns=['Time', 'Category', 'Value', 'Region'])

def get_new_data():
    """
    Simulates receiving a batch of new sales transactions.
    """
    global df_global
    
    now = datetime.datetime.now()
    
    # Generate 5 random transactions
    new_data = {
        'Time': [now] * 5,
        'Category': np.random.choice(['Electronics', 'Clothing', 'Home', 'Sports'], 5),
        'Value': np.random.randint(50, 500, 5),
        'Region': np.random.choice(['North', 'South', 'East', 'West'], 5)
    }
    
    df_new = pd.DataFrame(new_data)
    
    # Append to global storage
    df_global = pd.concat([df_global, df_new], ignore_index=True)
    
    # Keep only the last 100 rows to keep memory usage low for the demo
    if len(df_global) > 100:
        df_global = df_global.tail(100)
        
    return df_global