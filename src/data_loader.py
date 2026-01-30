import pandas as pd                                                                                                  
import json                                                                                                          
import glob                                                                                                          
from pathlib import Path                                                                                             
                                                                                                                      

def extract_key_metrics(row):  
    """Flattens nested metrics from Rally results."""  
    metrics = {} 
    op_metrics = row.get('results.op_metrics', []) 

    if isinstance(op_metrics, list): 
        for task in op_metrics:  
            task_name = task['task'] 
            if 'throughput' in task: 
                metrics[f'{task_name}_throughput'] = task['throughput']['mean'] 
            if 'latency' in task: 
                for key, val in task['latency'].items(): 
                    if key == 'unit': continue  
                    metric_suffix = 'mean' if key == 'mean' else f"p{key.split('_')[0]}" 
                    metrics[f'{task_name}_latency_{metric_suffix}'] = val 
    return pd.Series(metrics)  


def load_rally_data(data_dir_path): 
    """Scans directory for JSONs and returns a clean DataFrame.""" 
    # Convert string path to Path object and search recursively    
    files = glob.glob(f"{data_dir_path}/**/*.json", recursive=True) 

    if not files: 
        print(f"No JSON files found in {data_dir_path}") 
        return pd.DataFrame() 

    dfs = [] 
    for file in files: 
        with open(file, 'r') as f: 
            data = json.load(f) 
            df = pd.json_normalize(data) 
            dfs.append(df) 

    full_df = pd.concat(dfs, ignore_index=True) 

    if 'user-tags.run' in full_df.columns: 
        full_df = full_df[full_df['user-tags.run'] != 'warmup'] 

    metric_df = full_df.apply(extract_key_metrics, axis=1) 
    final_df = pd.concat([full_df[['user-tags.cluster']], metric_df], axis=1) 

    return final_df 
