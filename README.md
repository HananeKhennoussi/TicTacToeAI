# 🎮 Tic-Tac-Toe AI

Projet Python d’un jeu **Tic-Tac-Toe (Morpion)** avec intelligence artificielle, interface graphique et version web interactive.

---

## 🚀 Fonctionnalités

* 🎯 Mode **joueur vs IA**
* 👥 Mode **2 joueurs**
* 🤖 IA avec deux niveaux :

  * `easy` : coups aléatoires (facile à battre)
  * `hard` : algorithme **Minimax optimal** (imbattable)
* 🏆 Mode **tournoi** :

  * Best of 3 / 5 / 7
* 📊 Suivi des statistiques :

  * victoires joueur 1
  * victoires joueur 2 / IA
  * égalités
  * durée moyenne des parties
* 📈 Visualisation avec **Matplotlib**

---

## 🖥️ Versions du jeu

### 🔹 Version Desktop (Tkinter)

Interface graphique classique en Python.

```bash
python app.py
```

👉 Lance le jeu avec interface native (Tkinter)

---

### 🌐 Version Web (Streamlit)

Interface moderne accessible dans le navigateur.

```bash
streamlit run streamlit_app.py
```

👉 Ouvre automatiquement dans ton navigateur

---

## 🧠 Intelligence Artificielle

L’IA est implémentée dans `player.py` :

* Mode **easy** :

  * joue parfois aléatoirement
* Mode **hard** :

  * utilise l’algorithme **Minimax**
  * explore tous les coups possibles
  * choisit toujours le meilleur coup

➡️ Résultat : en mode *hard*, l’IA est **impossible à battre**.

---

## 📁 Structure du projet

```
TicTacToeAI/
│
├── src/
│   ├── board.py      # Gestion du plateau
│   ├── game.py       # Logique du jeu (Tkinter)
│   ├── player.py     # IA (Minimax)
│   └── __init__.py
│
├── app.py            # Lancement version desktop
├── streamlit_app.py  # Version web (Streamlit)
├── requirements.txt  # Dépendances
└── README.md
```

---

## ⚙️ Installation

1. Cloner le projet

```bash
git clone https://github.com/HananeKhennoussi/TicTacToeAI.git
cd TicTacToeAI
```

2. Installer les dépendances

```bash
pip install -r requirements.txt
```

Dépendances utilisées :

* numpy 
* matplotlib 
* streamlit 

---

## 🎮 Comment jouer

* Joueur 1 = **X**
* Joueur 2 / IA = **O**
* Clique sur une case pour jouer
* Le premier à aligner 3 symboles gagne

---

## 📊 Statistiques

Le jeu enregistre :

* nombre total de parties
* victoires / défaites
* égalités
* durée moyenne

Visualisation disponible avec un graphique 📈.

---

## 🧩 Fonctionnement du jeu

* Le plateau est géré avec **NumPy** 
* Vérification des coups et du gagnant :

  * lignes
  * colonnes
  * diagonales
* Gestion du tour et des états dans Streamlit 

---

## 🎯 Objectif du projet

Projet permettant de :

* pratiquer Python
* implémenter un algorithme IA (Minimax)
* créer une interface graphique (Tkinter)
* développer une app web interactive (Streamlit)

---

## 👨‍💻 Auteur

Khennoussi Hanane

