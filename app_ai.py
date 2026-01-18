import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from app_data import get_or_create_data

def predict_spending():
    df = get_or_create_data()
    
    # On ne garde que les dépenses
    depenses = df[df['montant'] < 0].copy()
    
    # On transforme la date en nombre de jours (pour que le modèle puisse calculer)
    depenses['jour_num'] = (depenses['date'] - depenses['date'].min()).dt.days
    
    # Préparation des données pour l'IA
    X = depenses[['jour_num']] # Variable explicative (le temps)
    y = depenses['montant'].abs() # Variable à prédire (le montant, en positif pour l'analyse)
    
    # Création et entraînement du modèle
    model = LinearRegression()
    model.fit(X, y)
    
    # Prédiction pour le jour 45 (environ un mois et demi après le début)
    future_day = np.array([[45]])
    prediction = model.predict(future_day)
    
    print("\n--- 🧠 PRÉDICTIONS IA (MACHINE LEARNING) ---")
    print(f"📈 Tendance : Pour chaque jour qui passe, tes dépenses varient.")
    print(f"🔮 Estimation d'une dépense future au jour 45 : {round(prediction[0], 2)} €")
    
    return model

if __name__ == "__main__":
    predict_spending()