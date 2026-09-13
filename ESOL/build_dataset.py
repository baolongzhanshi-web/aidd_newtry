from rdkit import Chem
from rdkit.Chem import Descriptors
import pandas as pd
import os


#处理smlies，转化特征函数
def smiles_process(smiles):

    #转换smlies形式
    mol = Chem.MolFromSmiles(smiles)

    #算出三个特征值
    MolLogP = Descriptors.MolLogP(mol)
    MolWt = Descriptors.MolWt(mol)
    NumRotatableBonds = Descriptors.NumRotatableBonds(mol)

    #单独去处理芳香比例
    count = 0
    for atom in mol.GetAtoms():
        if atom.GetIsAromatic():
            count +=1
    AromaticProportion = count / mol.GetNumAtoms()

    return [MolLogP,MolWt,NumRotatableBonds,AromaticProportion]

if __name__ == '__main__':

    base = os.path.dirname(os.path.abspath(__file__))
    data = pd.read_csv(os.path.join(base, 'delaney-processed.csv'))
    
    results = []
    for smi in data['smiles']:
        results.append(smiles_process(smi))
    
    df = pd.DataFrame(results, columns=['MolLogP', 'MolWt', 'NumRotatableBonds', 'AromaticProportion'])
    df['smiles'] = data['smiles']
    df['logS'] = data['measured log solubility in mols per litre']
    df.to_csv(os.path.join(base, 'esol_with_smiles.csv'), index=False)
        


    
    
    
