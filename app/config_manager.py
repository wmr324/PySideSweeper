import json
from pathlib import Path

CONFIG_FILE = Path("config.json")

DEFAULT_CONFIG = {
    "width": 10,
    "height": 10,
    "mines": 10,
    "theme": "default"
}

class ConfigManager:
    @staticmethod
    def load_config() -> dict:
        """Wczytuje konfigurację z pliku JSON. Jeśli plik nie istnieje, zwraca domyślną."""
        if not CONFIG_FILE.exists():
            ConfigManager.save_config(DEFAULT_CONFIG)
            return DEFAULT_CONFIG.copy()

        try:
            with open(CONFIG_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, OSError):
            return DEFAULT_CONFIG.copy()

    @staticmethod
    def save_config(config_data: dict) -> None:
        """Zapisuje słownik konfiguracji do pliku JSON."""
        with open(CONFIG_FILE, "w", encoding="utf-8") as f:
            json.dump(config_data, f, indent=4, ensure_ascii=False)