import numpy as np   
import pandas as pd  
import scipy.stats as stats  

def calculate_stats(control_series, test_series, metric_name): 
    """Calculates T-test and Cohens D for a specific metric.""" 
    c = control_series.dropna() 
    t = test_series.dropna() 

    if len(c) < 3 or len(t) < 3: 
        return None 

    mean_c, mean_t = np.mean(c), np.mean(t) 
    diff_pct = ((mean_t - mean_c) / mean_c) * 100 if mean_c != 0 else 0 

    # Determine hypothesis direction 
    if 'throughput' in metric_name: 
        alt = 'greater' # Higher throughput is better 
    else: 
        alt = 'less'    # Lower latency is better 
    
    t_stat, p_val = stats.ttest_ind(t, c, equal_var=False, alternative=alt) 

    # Cohens d 
    n1, n2 = len(c), len(t) 
    s1, s2 = np.var(c, ddof=1), np.var(t, ddof=1) 
    s_pooled = np.sqrt(((n1 - 1) * s1 + (n2 - 1) * s2) / (n1 + n2 - 2)) 
    cohens_d = (mean_t - mean_c) / s_pooled if s_pooled != 0 else 0 

    return { 
        'Metric': metric_name, 
        'Control_Mean': mean_c, 
        'Test_Mean': mean_t, 
        'Diff_Pct': diff_pct, 
        'P_Value': p_val, 
        'Significant': p_val < 0.05, 
        'Cohens_d': cohens_d 
    }                                                                                                                

def run_ab_test(df, control_group, test_group): 
    """Iterates through all metrics comparing two clusters.""" 
    print(f"Running A/B Test: {control_group} vs {test_group}") 

    df_c = df[df['user-tags.cluster'] == control_group] 
    df_t = df[df['user-tags.cluster'] == test_group] 

    results = [] 
    metric_cols = [c for c in df.columns if c != 'user-tags.cluster'] 

    for metric in metric_cols: 
        # Skip non-numeric columns if any slipped through 
        if not pd.api.types.is_numeric_dtype(df[metric]): 
            continue 

        stat_res = calculate_stats(df_c[metric], df_t[metric], metric) 
        if stat_res:
            results.append(stat_res) 

    return pd.DataFrame(results)
