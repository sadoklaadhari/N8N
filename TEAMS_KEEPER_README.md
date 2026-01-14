# Teams Keeper - Maintien d'Activité Microsoft Teams

**Auteur**: TIMSOFT Société  
**Version**: 1.0.0  
**Licence**: MIT  
**Support**: Windows, macOS, Linux

## 📋 Description

Teams Keeper est un script Python multiplateforme qui maintient Microsoft Teams actif et connecté en permanence en simulant une activité utilisateur régulière. Parfait pour éviter que Teams passe en mode "Away" ou "Idle".

## ✨ Caractéristiques

✅ **Simulation d'activité discrète**
- Mouvements souris aléatoires et minimes
- Appuis clavier inoffensifs
- Mode "silencieux" pour rester invisible

✅ **Monitoring intelligent**
- Vérifie que Teams est en cours d'exécution
- Récupère le statut Teams via API (optionnel)
- Logs horodatés détaillés

✅ **Configuration flexible**
- Fichier `config.ini` pour tous les paramètres
- Intervalle d'activité ajustable
- Mode silencieux vs visible

✅ **Multiplateforme**
- Windows, macOS, Linux
- Fonctionne avec Teams Desktop et Web

✅ **Robustesse**
- Gestion des erreurs gracieuse
- Reconnexion automatique
- Logs comprenant les erreurs et avertissements

## 🚀 Installation

### 1. Prérequis

- Python 3.7+
- pip (gestionnaire de paquets Python)

### 2. Installation des dépendances

```bash
# Installation de base (REQUISES)
pip install pyautogui psutil

# Pour support de l'API Teams (OPTIONNEL)
pip install requests

# Pour support des notifications (OPTIONNEL)
pip install discord.py  # Pour Discord
# ou
pip install slack-sdk   # Pour Slack
```

### 3. Télécharger les fichiers

```
teams_keeper.py       # Script principal
config.ini            # Fichier de configuration
README.md             # Ce fichier
```

## 💻 Utilisation

### Démarrage simple

```bash
python teams_keeper.py
```

### Avec configuration personnalisée

```bash
# Utiliser un fichier config différent
python teams_keeper.py --config custom.ini

# Définir l'intervalle d'activité (en secondes)
python teams_keeper.py --interval 600

# Mode silencieux (par défaut)
python teams_keeper.py --silent

# Mode visible
python teams_keeper.py --visible
```

### Afficher le statut

```bash
python teams_keeper.py --status
```

### Test d'activité (une seule action)

```bash
python teams_keeper.py --test
```

## ⚙️ Configuration

Modifiez `config.ini` pour personnaliser le comportement:

### Section [SETTINGS]

| Paramètre | Valeur | Description |
|-----------|--------|-------------|
| `activity_interval` | 300 | Intervalle d'activité en secondes (5 min par défaut) |
| `silent_mode` | True/False | Activité discrète (true) ou visible (false) |
| `enable_mouse` | True/False | Activer mouvements souris |
| `enable_keyboard` | True/False | Activer appuis clavier |
| `enable_monitoring` | True/False | Activer le monitoring de Teams |
| `check_teams_running` | True/False | Vérifier que Teams tourne |
| `log_level` | DEBUG/INFO/WARNING/ERROR | Niveau de détail des logs |
| `min_interval_variance` | -30 | Variance minimale (en secondes) |
| `max_interval_variance` | 60 | Variance maximale (en secondes) |

### Section [API] - OPTIONNEL

```ini
[API]
enable_teams_api = False
teams_api_token = YOUR_GRAPH_API_TOKEN
ping_interval = 60
```

**Comment obtenir un token Microsoft Graph** (optionnel):
1. Aller sur: https://portal.azure.com
2. Créer une application Azure AD
3. Générer un token avec permission `Presence.Read`
4. Copier le token dans `teams_api_token`

### Section [NOTIFICATIONS] - OPTIONNEL

```ini
[NOTIFICATIONS]
enable_notifications = True
notify_on_error = True
notify_teams_status = False
notification_service = discord
webhook_url = https://discord.com/api/webhooks/YOUR_WEBHOOK_ID
```

## 📊 Exemples de configuration

### Configuration légère (toutes les 10 minutes)
```ini
[SETTINGS]
activity_interval = 600
silent_mode = True
enable_mouse = True
enable_keyboard = False
```

### Configuration robuste (toutes les 3 minutes)
```ini
[SETTINGS]
activity_interval = 180
silent_mode = True
enable_mouse = True
enable_keyboard = True
enable_monitoring = True
check_teams_running = True
log_level = INFO
```

### Configuration visible (pour test)
```ini
[SETTINGS]
activity_interval = 300
silent_mode = False
enable_mouse = True
enable_keyboard = True
min_interval_variance = 0
max_interval_variance = 0
```

## 📜 Fichiers logs

Les logs sont enregistrés dans `teams_keeper.log`:

```
2026-01-14 14:32:15,123 - INFO - === Teams Keeper démarré (Windows) ===
2026-01-14 14:32:15,124 - INFO - Intervalle d'activité: 300s
2026-01-14 14:32:15,125 - INFO - Mode: Silencieux
2026-01-14 14:32:15,126 - INFO - 🚀 Démarrage du Teams Keeper
2026-01-14 14:32:15,127 - INFO - ✅ Teams Keeper actif
2026-01-14 14:32:18,234 - DEBUG - Activité souris: (1920,1080) → (1917,1082)
2026-01-14 14:32:18,235 - INFO - 🔄 Activité effectuée
2026-01-14 14:32:18,236 - DEBUG - Prochaine activité dans 315s
```

## 🔒 Sécurité & Confidentialité

⚠️ **AVERTISSEMENT LÉGAL**:

1. **Vérifiez votre contrat d'emploi** - Certaines entreprises interdisent d'automatiser l'activité
2. **Respectez la politique d'entreprise** - Consultez votre direction IT avant utilisation
3. **Utilisation responsable** - Ce script est destiné à maintenir une présence légitime
4. **Pas de détection de fraude** - Le script reste à un bas niveau d'activité pour éviter la détection

## 🐛 Dépannage

### "pyautogui not found"
```bash
pip install pyautogui
```

### "psutil not found"
```bash
pip install psutil
```

### Teams ne répond pas après quelques heures
- Augmentez la fréquence: `activity_interval = 180` (3 minutes)
- Activez le monitoring: `enable_monitoring = True`
- Vérifiez les logs pour les erreurs

### Les mouvements souris sont trop visibles
- Activez le mode silencieux: `silent_mode = True`
- Réduisez la variance: `max_interval_variance = 20`

### Permission denied sur macOS/Linux
```bash
chmod +x teams_keeper.py
```

## 📈 Performance

- **CPU**: < 1%
- **Mémoire**: < 50 MB
- **Réseau**: < 1 KB/jour (sans API)
- **Batterie**: Léger impact (mouvements souris)

## 🔄 Exécution en arrière-plan

### Windows (Task Scheduler)
```powershell
# Créer une tâche planifiée
$trigger = New-ScheduledTaskTrigger -AtStartup
$action = New-ScheduledTaskAction -Execute "python" -Argument "teams_keeper.py"
Register-ScheduledTask -TaskName "TeamsKeeper" -Trigger $trigger -Action $action
```

### macOS/Linux (Cron)
```bash
# Ajouter au crontab
crontab -e

# Ajouter la ligne:
@reboot cd /path/to/teams_keeper && python teams_keeper.py > teams_keeper.log 2>&1 &
```

### Windows (Batch file)
Créer `start_teams_keeper.bat`:
```batch
@echo off
cd /d "%~dp0"
python teams_keeper.py
pause
```

## 📞 Support & Contributions

**Problèmes?** Consultez les logs dans `teams_keeper.log`

**Améliorations proposées?** Nous acceptons les suggestions!

## 📝 Licence

MIT License - Libre d'utilisation commerciale et personnelle

---

**Made with ❤️ by TIMSOFT Société**
