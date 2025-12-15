import Bio.PDB as bp
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

parser = bp.PDBParser()

structure = parser.get_structure('Blah', '1TUP.pdb')
model = structure[0]
protein = model['B']
dna = model['E']

protein_atoms = list()
for atom in protein.get_atoms():
    if atom.get_name() == 'CA':
        protein_atoms.append(atom)

dna_atoms = list()
for atom in dna.get_atoms():
    if atom.get_name() == 'P':
        dna_atoms.append(atom)

matrix = np.zeros((len(protein_atoms), len(dna_atoms)))

for i, protein_atom in enumerate(protein_atoms):
    for j, dna_atom in enumerate(dna_atoms):
        if protein_atom-dna_atom < 10.0:
            matrix[i, j] = 1

sns.heatmap(matrix)
plt.title("Protein (Chain B) vs DNA (Chain E)")
plt.xlabel("DNA Residue Index")
plt.ylabel("Protein Residue Index")
plt.show()