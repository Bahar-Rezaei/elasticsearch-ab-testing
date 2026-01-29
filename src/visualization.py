import matplotlib.pyplot as plt    
import seaborn as sns  

def plot_top_metrics(df, stats_df, top_n=5): 
    """Plots boxplots for the most significant metrics.""" 
    sig_df = stats_df[stats_df['Significant'] == True].sort_values('P_Value') 

    if sig_df.empty: 
        print("No significant improvements found to plot.") 
        return                                                                                                       

    top_metrics = sig_df.head(top_n)['Metric'].tolist() 

    for metric in top_metrics: 
        plt.figure(figsize=(10, 6)) 
        sns.boxplot(data=df, x='user-tags.cluster', y=metric, showfliers=False, palette="Set2")  
        sns.stripplot(data=df, x='user-tags.cluster', y=metric, color='black', alpha=0.3)  
        plt.title(f"Comparison: {metric}\n(Lower P-value = Higher Confidence)") 
        plt.grid(True, alpha=0.3) 
        plt.show() 
