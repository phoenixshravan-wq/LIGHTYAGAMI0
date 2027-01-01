
import importlib

REQUIRED_MODULES = [
    "light_personality",
    "light_engine",
    "light_memory",
    "light_ai",
    "light_protection",
    "light_config",
    "light_access",
    "light_status",
    "light_greetings",
    "light_controls",
    "light_logger",
    "light_filter",
    "light_telegram"
]


def check_modules():
    print("Checking Light AI modules...")

    for module in REQUIRED_MODULES:
        try:
            importlib.import_module(module)
            print(f"[OK] {module}")
        except Exception as error:
            print(f"[ERROR] {module}: {error}")

    print("Module check finished.")


if __name__ == "__main__":
    check_modules()
