import pandas as pd
import numpy as np



def load_pathway_mask(path="pathway_mask_raw.csv"):
    df = pd.read_csv("pathway_mask_raw.csv", index_col=0)
    matrix = df.to_numpy(dtype=int)

    print("CSV shape:", df.shape)
    # Remove pathways with fewer than 10 genes
    pathway_mask = np.sum(matrix, axis=0) >= 10
    matrix = matrix[:, pathway_mask]
    print("After pathway filter:", matrix.shape)

    # Remove genes not in any pathway
    gene_mask = np.sum(matrix, axis=1) > 0
    matrix = matrix[gene_mask, :]
    print("After gene filter:", matrix.shape)

    return matrix



