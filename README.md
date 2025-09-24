# Approximation de π avec la méthode de Monte Carlo 🎲

Ce projet illustre comment approximer la valeur de **π** à l'aide de la **méthode de Monte Carlo**.  
L’idée est simple : on génère des points aléatoires dans un carré et on compte combien tombent dans le cercle inscrit.  
La proportion permet d’estimer π.

---

## 🔹 Principe

1. On génère `N` points aléatoires dans le carré de côté 2, centré en (1,1).  
2. On vérifie combien tombent à l’intérieur du cercle unité :  
   \[
   (x - 1)^2 + (y - 1)^2 \leq 1
   \]  
3. La proportion de points dans le cercle donne une estimation de π :  
   \[
   \pi \approx \frac{\text{Points dans le cercle}}{\text{Points totaux}} \times 4
   \]

---

## 🔹 Exemple de résultat visuel

Voici un exemple avec 20 000 points :  

![Exemple Monte Carlo](docs/montecarlo_plot.png)

- Points **bleus** : à l’intérieur du cercle.  
- Points **rouges** : à l’extérieur.  
- Le cercle noir est tracé pour référence.  

---

## 🔹 Utilisation

### Lancer le script principal
```bash
python src/montecarlo_pi.py
