import sys
import os


if sys.prefix == sys.base_prefix:
    raise Exception("Скрипт нужно запускать внутри виртуального окружения - (../captaink/bin/activate)")

with open("requirements.txt", "w") as f:
    f.write("beautifulsoup4\n")
    f.write("pytest\n")

os.system("pip install -r requirements.txt")

os.system("pip freeze")

os.system("pip freeze > requirements.txt")
