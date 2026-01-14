#!/usr/bin/env python3
"""
Teams Activity Keeper - Maintient Microsoft Teams actif et connecté
Auteur: TIMSOFT Société
Version: 1.0.0
"""

import os
import sys
import time
import random
import logging
import configparser
import threading
import json
from datetime import datetime
from pathlib import Path

# Dépendances optionnelles pour plateforme-spécifique
try:
    import pyautogui
    PYAUTOGUI_AVAILABLE = True
except ImportError:
    PYAUTOGUI_AVAILABLE = False
    print("⚠️  pyautogui non installé. Installer: pip install pyautogui")

try:
    import psutil
    PSUTIL_AVAILABLE = True
except ImportError:
    PSUTIL_AVAILABLE = False
    print("⚠️  psutil non installé. Installer: pip install psutil")

try:
    import requests
    REQUESTS_AVAILABLE = True
except ImportError:
    REQUESTS_AVAILABLE = False

# Détection du système d'exploitation
import platform
OS_SYSTEM = platform.system()  # "Windows", "Darwin" (macOS), "Linux"


class TeamsKeeper:
    """Gestionnaire d'activité Teams"""

    def __init__(self, config_file="config.ini"):
        """Initialiser le keeper"""
        self.config_file = config_file
        self.config = configparser.ConfigParser()
        self.running = False
        self.teams_running = False
        self.activity_thread = None
        self.monitor_thread = None
        
        # Charger configuration
        self.load_config()
        
        # Initialiser logging
        self.setup_logging()
        
        self.logger = logging.getLogger(__name__)
        self.logger.info(f"=== Teams Keeper started ({OS_SYSTEM}) ===")
        self.logger.info(f"Activity interval: {self.activity_interval}s")
        self.logger.info(f"Mode: {'Silent' if self.silent_mode else 'Visible'}")

    def load_config(self):
        """Charger la configuration depuis config.ini"""
        if not os.path.exists(self.config_file):
            self.create_default_config()
        
        self.config.read(self.config_file)
        
        # Settings par défaut
        settings = self.config['SETTINGS']
        self.activity_interval = int(settings.get('activity_interval', 300))
        self.silent_mode = settings.getboolean('silent_mode', True)
        self.enable_mouse = settings.getboolean('enable_mouse', True)
        self.enable_keyboard = settings.getboolean('enable_keyboard', True)
        self.enable_monitoring = settings.getboolean('enable_monitoring', True)
        self.log_level = settings.get('log_level', 'INFO')
        self.check_teams_running = settings.getboolean('check_teams_running', True)
        self.min_interval = int(settings.get('min_interval_variance', 30))
        self.max_interval = int(settings.get('max_interval_variance', 60))

    def create_default_config(self):
        """Créer un fichier config.ini par défaut"""
        config = configparser.ConfigParser()
        config['SETTINGS'] = {
            'activity_interval': '300',  # 5 minutes
            'silent_mode': 'True',  # Activité discrète
            'enable_mouse': 'True',  # Mouvements souris
            'enable_keyboard': 'True',  # Appuis clavier
            'enable_monitoring': 'True',  # Monitoring Teams
            'check_teams_running': 'True',  # Vérifier que Teams tourne
            'log_level': 'INFO',  # DEBUG, INFO, WARNING, ERROR
            'min_interval_variance': '30',  # Variance min (secondes)
            'max_interval_variance': '60',  # Variance max (secondes)
            'log_file': 'teams_keeper.log'
        }
        config['API'] = {
            'enable_teams_api': 'False',  # API Teams (nécessite token)
            'teams_api_token': '',
            'ping_interval': '60'
        }
        config['NOTIFICATIONS'] = {
            'enable_notifications': 'False',
            'notify_on_error': 'True',
            'notify_teams_status': 'False'
        }
        
        with open(self.config_file, 'w') as f:
            config.write(f)
        
        print(f"✅ Fichier config.ini créé: {self.config_file}")

    def setup_logging(self):
        """Configurer le logging"""
        settings = self.config['SETTINGS']
        log_file = settings.get('log_file', 'teams_keeper.log')
        log_level = getattr(logging, settings.get('log_level', 'INFO'))
        
        logging.basicConfig(
            level=log_level,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(log_file),
                logging.StreamHandler(sys.stdout)
            ]
        )

    def is_teams_running(self):
        """Vérifier si Teams est en cours d'exécution"""
        if not PSUTIL_AVAILABLE:
            return True  # Supposer que Teams tourne si psutil non disponible
        
        try:
            teams_process_names = {
                'Windows': ['Teams.exe', 'ms-teams.exe'],
                'Darwin': ['Teams'],  # macOS
                'Linux': ['teams', 'microsoft-teams']
            }
            
            process_names = teams_process_names.get(OS_SYSTEM, ['Teams'])
            
            for proc in psutil.process_iter(['name']):
                if any(proc.info['name'].lower() == name.lower() for name in process_names):
                    return True
            
            return False
        except Exception as e:
            self.logger.warning(f"Error checking Teams status: {e}")
            return True

    def get_teams_status(self):
        """Récupérer le statut Teams (si API disponible)"""
        if not REQUESTS_AVAILABLE:
            return "Unknown"
        
        try:
            api_settings = self.config['API']
            if not api_settings.getboolean('enable_teams_api', False):
                return "Unknown"
            
            token = api_settings.get('teams_api_token', '')
            if not token:
                return "Unknown"
            
            # Endpoint Microsoft Graph pour status
            headers = {'Authorization': f'Bearer {token}'}
            response = requests.get(
                'https://graph.microsoft.com/v1.0/me/presence',
                headers=headers,
                timeout=5
            )
            
            if response.status_code == 200:
                status = response.json().get('availability', 'Unknown')
                return status
            
            return "Unknown"
        except Exception as e:
            self.logger.warning(f"Error fetching Teams status: {e}")
            return "Unknown"

    def simulate_mouse_activity(self):
        """Simuler une activité souris discrète"""
        if not self.enable_mouse or not PYAUTOGUI_AVAILABLE:
            return
        
        try:
            # Obtenir position actuelle
            current_x, current_y = pyautogui.position()
            
            if self.silent_mode:
                # Mouvement très discret (2-3 pixels)
                offset_x = random.randint(-3, 3)
                offset_y = random.randint(-3, 3)
                duration = random.uniform(0.1, 0.3)
            else:
                # Mouvement plus visible
                offset_x = random.randint(-20, 20)
                offset_y = random.randint(-20, 20)
                duration = random.uniform(0.5, 1.5)
            
            new_x = max(0, min(current_x + offset_x, pyautogui.size()[0]))
            new_y = max(0, min(current_y + offset_y, pyautogui.size()[1]))
            
            pyautogui.moveTo(new_x, new_y, duration=duration)
            time.sleep(0.2)
            pyautogui.moveTo(current_x, current_y, duration=duration * 0.5)
            
            self.logger.debug(f"Activité souris: ({current_x},{current_y}) → ({new_x},{new_y})")
        except Exception as e:
            self.logger.error(f"Mouse activity error: {e}")

    def simulate_keyboard_activity(self):
        """Simuler une activité clavier inoffensive"""
        if not self.enable_keyboard or not PYAUTOGUI_AVAILABLE:
            return
        
        try:
            # Touches neutres qui n'affectent pas l'application
            neutral_keys = ['shift', 'ctrl', 'alt', 'capslock']
            key = random.choice(neutral_keys)
            
            pyautogui.press(key)
            time.sleep(0.1)
            
            self.logger.debug(f"Activité clavier: {key}")
        except Exception as e:
            self.logger.error(f"Keyboard activity error: {e}")

    def perform_activity(self):
        """Effectuer une activité (souris ET/OU clavier)"""
        if random.choice([True, False]):
            self.simulate_mouse_activity()
        else:
            self.simulate_keyboard_activity()

    def monitor_teams(self):
        """Thread de monitoring de Teams"""
        while self.running:
            try:
                teams_status = self.get_teams_status()
                teams_running = self.is_teams_running()
                
                if self.teams_running != teams_running:
                    self.teams_running = teams_running
                    status = "en cours d'exécution" if teams_running else "arrêté"
                    
                    if teams_running:
                        self.logger.info(f"[OK] Teams {status}")
                    else:
                        self.logger.warning(f"[WARN] Teams {status}")
                
                if teams_status != "Unknown":
                    self.logger.info(f"Statut Teams: {teams_status}")
                
                time.sleep(30)  # Vérifier toutes les 30s
            except Exception as e:
                self.logger.error(f"Monitoring error: {e}")
                time.sleep(30)

    def activity_loop(self):
        """Boucle principale d'activité"""
        while self.running:
            try:
                # Vérifier que Teams tourne
                if self.check_teams_running:
                    if not self.is_teams_running():
                        self.logger.warning("[WARN] Teams n'est pas en cours d'exécution")
                        time.sleep(60)
                        continue
                
                # Effectuer l'activité
                self.perform_activity()
                self.logger.info("[ACTIVITY] Activity performed")
                
                # Intervalle avec variance aléatoire
                interval = self.activity_interval
                variance = random.randint(-self.min_interval, self.max_interval)
                actual_interval = max(30, interval + variance)  # Min 30s
                
                self.logger.debug(f"Prochaine activité dans {actual_interval}s")
                time.sleep(actual_interval)
            
            except KeyboardInterrupt:
                self.logger.info("[STOP] Keeper stopped (Ctrl+C)")
                self.stop()
            except Exception as e:
                self.logger.error(f"Activity loop error: {e}")
                time.sleep(60)

    def start(self):
        """Démarrer le Teams Keeper"""
        if self.running:
            self.logger.warning("Teams Keeper is already running")
            return
        
        self.running = True
        self.logger.info("[START] Starting Teams Keeper")
        
        # Thread d'activité
        self.activity_thread = threading.Thread(target=self.activity_loop, daemon=True)
        self.activity_thread.start()
        
        # Thread de monitoring (optionnel)
        if self.enable_monitoring:
            self.monitor_thread = threading.Thread(target=self.monitor_teams, daemon=True)
            self.monitor_thread.start()
        
        self.logger.info("[OK] Teams Keeper is active")
        
        # Garder le programme en vie
        try:
            while self.running:
                time.sleep(1)
        except KeyboardInterrupt:
            self.stop()

    def stop(self):
        """Arrêter le Teams Keeper"""
        if not self.running:
            return
        
        self.running = False
        self.logger.info("[STOP] Stopping Teams Keeper")
        
        if self.activity_thread:
            self.activity_thread.join(timeout=5)
        if self.monitor_thread:
            self.monitor_thread.join(timeout=5)
        
        self.logger.info("[OK] Teams Keeper stopped")
        sys.exit(0)

    def print_status(self):
        """Afficher le statut actuel"""
        print("\n" + "="*50)
        print("📊 TEAMS KEEPER - STATUS")
        print("="*50)
        print(f"État: {'🟢 Actif' if self.running else '🔴 Inactif'}")
        print(f"Teams en cours: {'✅' if self.is_teams_running() else '❌'}")
        print(f"Mode: {'🤫 Silencieux' if self.silent_mode else '👁️  Visible'}")
        print(f"Intervalle d'activité: {self.activity_interval}s")
        print(f"Mouvement souris: {'✅' if self.enable_mouse else '❌'}")
        print(f"Activité clavier: {'✅' if self.enable_keyboard else '❌'}")
        print(f"Monitoring: {'✅' if self.enable_monitoring else '❌'}")
        print(f"OS: {OS_SYSTEM}")
        print(f"pyautogui: {'✅' if PYAUTOGUI_AVAILABLE else '❌'}")
        print(f"psutil: {'✅' if PSUTIL_AVAILABLE else '❌'}")
        print("="*50 + "\n")


def main():
    """Point d'entrée principal"""
    import argparse
    
    parser = argparse.ArgumentParser(
        description='Teams Activity Keeper - Maintenir Teams actif',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Exemples:
  python teams_keeper.py                    # Démarrer avec config.ini
  python teams_keeper.py --config custom.ini
  python teams_keeper.py --silent          # Mode silencieux
  python teams_keeper.py --interval 600    # 10 minutes d'intervalle
  python teams_keeper.py --status          # Afficher le statut
        """
    )
    
    parser.add_argument('--config', default='config.ini',
                       help='Fichier de configuration (défaut: config.ini)')
    parser.add_argument('--interval', type=int,
                       help='Intervalle d\'activité en secondes (override config)')
    parser.add_argument('--silent', action='store_true',
                       help='Forcer le mode silencieux')
    parser.add_argument('--visible', action='store_true',
                       help='Forcer le mode visible')
    parser.add_argument('--status', action='store_true',
                       help='Afficher le statut et quitter')
    parser.add_argument('--test', action='store_true',
                       help='Effectuer une activité de test')
    
    args = parser.parse_args()
    
    # Créer le keeper
    keeper = TeamsKeeper(args.config)
    
    # Appliquer les overrides
    if args.interval:
        keeper.activity_interval = args.interval
    if args.silent:
        keeper.silent_mode = True
    if args.visible:
        keeper.silent_mode = False
    
    # Afficher le statut
    if args.status:
        keeper.print_status()
        return
    
    # Test d'activité
    if args.test:
        print("🧪 Test d'activité...")
        keeper.perform_activity()
        print("✅ Test effectué")
        return
    
    # Afficher les informations de démarrage
    keeper.print_status()
    
    # Démarrer
    try:
        keeper.start()
    except KeyboardInterrupt:
        keeper.stop()


if __name__ == '__main__':
    main()
