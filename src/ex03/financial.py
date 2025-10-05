import sys
import time
from bs4 import BeautifulSoup


def get_financial_data_from_file(field):
    with open("sample.html", "r", encoding="utf-8") as f:
        html = f.read()

    time.sleep(5)

    soup = BeautifulSoup(html, "html.parser")

    matches = soup.find_all(string=lambda text: text and field in text)

    if not matches:
        raise Exception(f"'{field}' не найдено")

    for match in matches:
        parent = match.find_parent()
        if not parent:
            continue


        numbers = []
        for sibling in parent.find_all_next():
            text = sibling.get_text(strip=True)
            if text.replace(",", "").isdigit():
                numbers.append(text)
            elif numbers:
                break

        if numbers:
            return tuple([field] + numbers)

    raise Exception(f" '{field}' не найдено")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print('python financial.py MSFT "Total Revenue"')
        sys.exit(1)

    ticker = sys.argv[1]
    field = sys.argv[2]

    try:
        result = get_financial_data_from_file(field)
        print(result)
    except Exception as e:
        print("Ошибка:", e)
