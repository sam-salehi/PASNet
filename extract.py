import requests
import pandas as pd
from io import StringIO

# Download Reactome pathways from MSigDB (Gene Matrix Transposed format)
# Requires registration for API key if you use official API.
# This link uses the open c2.cp.reactome.v2023.1.Hs.gmt file (human Reactome set)
url = "https://data.broadinstitute.org/gsea-msigdb/msigdb/release/2023.1.Hs/c2.cp.reactome.v2023.1.Hs.entrez.gmt"

response = requests.get(url)
if response.status_code != 200:
    raise RuntimeError(f"Failed to fetch MSigDB Reactome gene sets {response.status_code}")

# Parse GMT format: each line = pathway_name, description, gene1, gene2, ...
pathway_to_genes = {}
for line in response.text.strip().split("\n"):
    parts = line.strip().split("\t")
    pathway = parts[0]
    genes = parts[2:]  # skip URL/description
    pathway_to_genes[pathway] = genes

# Collect all unique genes
all_genes = sorted({gene for genes in pathway_to_genes.values() for gene in genes})

print(f"Extracted {len(all_genes)} genomes. Will push onto database.")

mask_df = pd.DataFrame(0, index=all_genes, columns=pathway_to_genes.keys(), dtype=int)

for pathway, genes in pathway_to_genes.items():
    mask_df.loc[genes, pathway] = 1  # mark gene membership

mask_df.to_csv("pathway_mask_raw.csv")

print(f"Mask shape: {mask_df.shape}")
print(mask_df.head())
