# Elasticsearch Infrastructure A/B Testing 

## Project Overview 
This project performs a statistical analysis of Elasticsearch cluster performance across different AWS EC2 instance
generations (AMD m6a vs. Graviton m7g/m8g). The goal was to validate if migrating to ARM-based architecture provides
statistically significant performance improvements. 

## Key Findings
* **Graviton m8g** showed a **97% reduction in latency** for `term` and `phrase` queries compared to m6a. 
* **Throughput** increased by **1.6%** on m8g instances.
* Statistical significance was confirmed using **Welch’s t-test** (p < 0.05).

## Usage 
1. Install dependencies: 
 `pip install -r requirements.txt`
 2. Run the analysis: 
`jupyter notebook notebooks/analysis.ipynb` 
