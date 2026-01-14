#!/bin/bash

# Installation des dépendances pour Teams Keeper
# Auteur: TIMSOFT Société

echo "====================================================="
echo "Teams Keeper - Installation des dépendances"
echo "====================================================="
echo ""

# Vérifier que Python est installé
if ! command -v python3 &> /dev/null; then
    echo "❌ ERREUR: Python3 n'est pas installé"
    echo ""
    echo "Installation sur macOS (Homebrew):"
    echo "  brew install python3"
    echo ""
    echo "Installation sur Linux (Ubuntu/Debian):"
    echo "  sudo apt-get install python3 python3-pip"
    echo ""
    echo "Installation sur Linux (Fedora/CentOS):"
    echo "  sudo dnf install python3 python3-pip"
    exit 1
fi

echo "✅ Python trouvé:"
python3 --version
echo ""

echo "⏳ Installation des dépendances REQUISES..."
echo ""

# Dépendances requises
pip3 install --upgrade pip
pip3 install pyautogui psutil

if [ $? -ne 0 ]; then
    echo "❌ Erreur lors de l'installation des dépendances requises"
    exit 1
fi

echo ""
echo "✅ Dépendances requises installées avec succès!"
echo ""

# Dépendances optionnelles
read -p "Installer les dépendances OPTIONNELLES? (o/n): " optional

if [[ "$optional" == "o" || "$optional" == "O" ]]; then
    echo ""
    echo "⏳ Installation des dépendances optionnelles..."
    pip3 install requests discord.py slack-sdk
    echo "✅ Dépendances optionnelles installées!"
else
    echo "✓ Installation optionnelle ignorée"
fi

echo ""
echo "====================================================="
echo "✅ Installation terminée!"
echo "====================================================="
echo ""
echo "Pour démarrer Teams Keeper:"
echo "  python3 teams_keeper.py"
echo ""
echo "Pour voir les options:"
echo "  python3 teams_keeper.py --help"
echo ""
