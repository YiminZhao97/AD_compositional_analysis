import pandas as pd
import anndata as ad
import numpy as np


celltype_count = pd.read_csv('/Users/zhaoyimin/Desktop/UW/Applied Proj/data/patient_celltype_count.csv', 
                                index_col=0)
patient_metadata = pd.read_csv('/Users/zhaoyimin/Desktop/UW/Applied Proj/data/patient_metadata.csv', 
                                index_col=0)

# Ensure patient IDs match between the two datasets
common_patients = celltype_count.index.intersection(patient_metadata.index)

# Subset to common patients
X = celltype_count.loc[common_patients]
obs = patient_metadata.loc[common_patients]

# Create AnnData object
adata = ad.AnnData(X=X, obs=obs)

# Set var names (cell types)
adata.var_names = X.columns

adata.write_h5ad('/Users/zhaoyimin/Desktop/UW/Applied Proj/data/patient_proportion_data.h5ad')
