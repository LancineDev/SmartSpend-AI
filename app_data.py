import pandas as pd
import numpy as np
import os
from datetime import datetime, timedelta

def get_or_create_data():
    filename = 'transactions.csv'
    
    # 1. Génération massive de données (Si on veut écraser l'ancien petit fichier)
    # Pour forcer la mise à jour, tu peux supprimer manuellement ton ancien transactions.csv
    if not os.path.exists(filename):
        print("🚀 Génération d'un dataset massif pour 2024-2025...")
        categories = {
            'Salaire': [2500, 3500, 0.05], # Montant min, max, probabilité
            'Loyer': [-900, -800, 0.05],
            'Alimentation': [-60, -10, 0.40],
            'Transport': [-50, -20, 0.15],
            'Loisirs': [-150, -20, 0.20],
            'Santé': [-100, -10, 0.10],
            'Abonnements': [-20, -10, 0.05]
        }
        
        data = []
        # On génère sur 730 jours (2 ans)
        start_date = datetime(2024, 1, 1)
        
        for i in range(1500): # 1500 transactions
            date = start_date + timedelta(days=np.random.randint(0, 730))
            cat = np.random.choice(list(categories.keys()), p=[0.05, 0.05, 0.4, 0.15, 0.2, 0.1, 0.05])
            conf = categories[cat]
            montant = np.random.uniform(conf[0], conf[1])
            data.append([date, cat, round(montant, 2)])
        
        df = pd.DataFrame(data, columns=['date', 'categorie', 'montant'])
        df.to_csv(filename, index=False)
    else:
        df = pd.read_csv(filename)
    
    # 2. Nettoyage
    df['date'] = pd.to_datetime(df['date'])
    df['mois'] = df['date'].dt.strftime('%Y-%m')
    df['type'] = df['montant'].apply(lambda x: 'Revenu' if x > 0 else 'Dépense')
    return df.sort_values('date')

if __name__ == "__main__":
    # Test rapide
    df = get_or_create_data()
    print(f"✅ Terminé ! Nouveau dataset de {len(df)} transactions prêt.")