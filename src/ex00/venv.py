import os

def main():

    venv_path = os.environ.get("VIRTUAL_ENV")
    if venv_path:
        print(f"Твое виртуальное окружение {venv_path}")
    else:
        print("У тебя нет активного виртуального окружения")
        print("source ../captaink/bin/activate")


if __name__ == "__main__":
    main()
