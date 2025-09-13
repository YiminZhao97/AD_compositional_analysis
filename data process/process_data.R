library(Seurat)

data = load('/Users/zhaoyimin/Desktop/UW/Applied Proj/QCd_louvain_multi_clustered_harmony_ws_39pcs_PU1_33s_MGsub_rm511_20250614.rdata')

patient_celltype_count = table(ss_data_norm$UWA, ss_data_norm$SCT_snn_res.0.2)

write.csv(patient_celltype_count, '/Users/zhaoyimin/Desktop/UW/Applied Proj/data/patient_celltype_count.csv')



# Extract unique patient-level metadata
patient_metadata = ss_data_norm@meta.data[!duplicated(ss_data_norm@meta.data$UWA), ]
rownames(patient_metadata) = patient_metadata$UWA

# Save patient metadata to CSV
write.csv(patient_metadata, '/Users/zhaoyimin/Desktop/UW/Applied Proj/data/patient_metadata.csv')