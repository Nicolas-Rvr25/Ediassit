# 🎓 EdIAssist

EdIAssist est une application éducative basée sur l'intelligence artificielle qui permet de transformer un cours en ressources d'apprentissage interactives.

L'utilisateur peut importer ou saisir un cours, puis l'application utilise l'API Google Gemini pour :

- 📝 Générer un résumé clair et structuré du cours
- 🎴 Créer automatiquement des flashcards pour la révision
- ❓ Générer des QCM pour tester ses connaissances
- 🤖 Faciliter l'apprentissage grâce à l'IA

---

## ✨ Fonctionnalités

### Résumé automatique
Analyse le contenu d'un cours et génère un résumé synthétique mettant en avant les notions essentielles.

### Génération de flashcards
Création automatique de cartes question/réponse pour faciliter la mémorisation.

### Génération de QCM
Création de questionnaires à choix multiples avec propositions et réponses.

### Interface graphique
Application simple à utiliser grâce à une interface graphique développée en Python.

---

## 🛠️ Technologies utilisées

- Python
- CustomTkinter (Interface graphique)
- Google Gemini API
- Gestion des variables d'environnement avec `.env`

---

## 📂 Structure du projet

```text
EDIASSIST/
│
├── GUI_EDIASSIST.py       # Interface graphique principale
├── ia.py                  # Communication avec Gemini
├── info_qcm.py            # Gestion des QCM
├── algorithme_tri.py      # Fonctions utilitaires
├── test_flash_final_2.py  # Tests Flashcards
├── test_qcm_final.py      # Tests QCM
├── .env                   # Clé API Gemini (non versionnée)
├── README.md
└── ...
```

---

## ⚙️ Installation

### 1. Cloner le projet

```bash
git clone <url-du-repo>
cd EDIASSIST
```

### 2. Installer les dépendances

```bash
pip install -r requirements.txt
```

---

## 🔑 Configuration de l'API Gemini

Créer un fichier `.env` à la racine du projet :

```env
HEADERS=VOTRE_HEADER
API_KEY=VOTRE_CLE_API_GEMINI
```

Vous pouvez obtenir une clé API depuis Google AI Studio.

---

## 🚀 Lancement de l'application

L'application se lance via l'interface graphique :

```bash
python GUI_EDIASSIST.py
```

---

## 📖 Utilisation

1. Lancer l'application.
2. Importer ou saisir un cours.
3. Choisir l'action souhaitée :
   - Résumer le cours
   - Générer des flashcards
   - Générer un QCM
4. Consulter les résultats directement dans l'application.

---

## 🎯 Objectif du projet

EdIAssist a été développé pour aider les étudiants à apprendre plus efficacement en transformant automatiquement leurs supports de cours en outils de révision interactifs grâce à l'intelligence artificielle.

---

## 👨‍💻 Auteur

Nicolas RIVIERE