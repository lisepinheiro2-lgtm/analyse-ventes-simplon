import plotly.express as px
import pandas as pd

données = pd.read_csv('https://docs.google.com/spreadsheets/d/e/2PACX-1vSC4KusfFzvOsr8WJRgozzsCxrELW4G4PopUkiDbvrrV2lg0S19-zeryp02MC9WYSVBuzGCUtn8ucZW/pub?output=csv')

figure_region = px.pie(données, values='qte', names='region', title='quantité vendue par région')

figure_region.write_html('ventes-par-region.html')

print('ventes-par-region.html généré avec succès !')

figure_produit = px.pie(données, values='qte', names='produit', title='quantité vendue par produit')

figure_produit.write_html('ventes-par-produit.html')

print('ventes-par-produit.html généré avec succès !')

données['chiffre_affaires']= données['prix'] * données['qte']

figure_chiffre_affaires = px.pie(données, values='chiffre_affaires', names='produit', title='chiffre-affaires-par-produit')

figure_chiffre_affaires.write_html('chiffre-affaires-par-produit.html')

print('chiffre-affaires-par-produit.html généré avec succès !')