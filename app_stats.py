import pandas as pd
from app_data import get_or_create_data

def generate_stats():
    # On récupère les données nettoyées de l'étape 1
    df = get_or_create_data()
    
    print("\n--- 📊 ANALYSE STRATÉGIQUE DES DÉPENSES ---")
    
    # 1. Total des Revenus vs Dépenses
    bilan = df.groupby('type')['montant'].sum()
    print(f"\n💰 BILAN GLOBAL :")
    print(bilan)
    
    # 2. Top 3 des catégories de dépenses
    print(f"\n🍕 TOP 3 DES POSTES DE DÉPENSES :")
    depenses = df[df['type'] == 'Dépense']
    top_categories = depenses.groupby('categorie')['montant'].sum().sort_values().head(3)
    print(top_categories)
    
    # 3. Épargne potentielle (Solde restant)
    solde = df['montant'].sum()
    print(f"\n💵 SOLDE RESTANT : {round(solde, 2)} €")
    
    return df

if __name__ == "__main__":
    generate_stats()