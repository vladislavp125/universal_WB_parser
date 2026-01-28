import requests
import pandas as pd
import time
import logging
from seleniumbase import Driver

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

SEARCH_URL = "https://www.wildberries.ru/__internal/search/exactmatch/ru/common/v18/search"
QUERY = "пальто из натуральной шерсти"

HEADERS = {
    'accept': '*/*',
    'accept-language': 'ru-RU,ru;q=0.9,en-US;q=0.8,en;q=0.7',
    'referer': 'https://www.wildberries.ru/',
    'sec-ch-ua': '"Not(A:Brand";v="8", "Chromium";v="144", "Google Chrome";v="144"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-origin',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36',
    'x-requested-with': 'XMLHttpRequest',
}

DEFAULT_PARAMS = {
    'ab_testing': 'false',
    'appType': '1',
    'curr': 'rub',
    'dest': '-1205337',
    'lang': 'ru',
    'resultset': 'catalog',
    'sort': 'popular',
    'spp': '30',
    'suppressSpellcheck': 'false',
}


def get_token():
    driver = Driver(uc=True, headless=True)

    try:
        driver.open("https://www.wildberries.ru/")

        for i in range(5):
            cookies = driver.execute_cdp_cmd("Network.getAllCookies", {})
            for c in cookies.get("cookies", []):
                if c.get("name") == "x_wbaas_token":
                    logging.info("токен получен")
                    return c.get("value")
            time.sleep(3)

        logging.error("не удалось получить токен")
        return None
    finally:
        driver.quit()


def get_basket(nm):
    short_id = nm // 100000

    if short_id <= 143: return "01"
    elif short_id <= 287: return "02"
    elif short_id <= 431: return "03"
    elif short_id <= 719: return "04"
    elif short_id <= 1007: return "05"
    elif short_id <= 1061: return "06"
    elif short_id <= 1115: return "07"
    elif short_id <= 1169: return "08"
    elif short_id <= 1313: return "09"
    elif short_id <= 1601: return "10"
    elif short_id <= 1655: return "11"
    elif short_id <= 1919: return "12"
    elif short_id <= 2045: return "13"
    elif short_id <= 2189: return "14"
    elif short_id <= 2405: return "15"
    else: return "16"


def get_card_url(nm):
    basket = get_basket(nm)
    vol = nm // 100000
    part = nm // 1000
    return f"https://basket-{basket}.wbbasket.ru/vol{vol}/part{part}/{nm}/info/ru/card.json"


def get_image_urls(nm, pics):
    if not pics:
        pics = 1

    basket = get_basket(nm)
    vol = nm // 100000
    part = nm // 1000

    urls = []
    for i in range(1, pics + 1):
        urls.append(f"https://basket-{basket}.wbbasket.ru/vol{vol}/part{part}/{nm}/images/big/{i}.webp")

    return ", ".join(urls)


def format_options(options):
    if not options:
        return ""

    result = []
    for opt in options:
        name = opt.get("name", "")
        value = opt.get("value", "")
        if name and value:
            result.append(f"{name}: {value}")

    return "; ".join(result)


def get_country(options):
    if not options:
        return ""

    for opt in options:
        if "страна" in opt.get("name", "").lower():
            return opt.get("value", "")

    return ""


def get_card(nm):
    url = get_card_url(nm)

    try:
        r = requests.get(url, timeout=10)
        if r.status_code == 200:
            return r.json()
    except:
        pass

    return None


def search_products(query, token, max_pages=100):
    products = []
    current_token = token

    for page in range(1, max_pages + 1):
        params = DEFAULT_PARAMS.copy()
        params["query"] = query
        params["page"] = str(page)

        for attempt in range(3):
            r = requests.get(
                SEARCH_URL,
                params=params,
                cookies={"x_wbaas_token": current_token},
                headers=HEADERS,
                timeout=15
            )

            if r.status_code == 498:
                logging.warning("токен протух, обновляем")
                current_token = get_token()
                if not current_token:
                    return products
                continue

            if r.status_code != 200:
                logging.error(f"ошибка {r.status_code}")
                break

            try:
                data = r.json()
                items = data.get("products", [])

                if not items:
                    logging.info(f"стр {page} пустая, конец")
                    return products

                products.extend(items)
                logging.info(f"стр {page}: +{len(items)} (всего {len(products)})")
                break
            except:
                logging.error("ошибка парсинга json")
                break

        time.sleep(0.5)

    return products


def collect_data(products):
    data = []
    total = len(products)

    for i, p in enumerate(products, 1):
        nm = p.get("id")
        if not nm:
            continue

        if i % 200 == 0:
            logging.info(f"обработано {i}/{total}")

        card = get_card(nm)

        sizes = p.get("sizes", [])
        size_names = [s.get("name", "") for s in sizes if s.get("name")]

        price = 0
        if sizes and sizes[0].get("price"):
            price = sizes[0]["price"].get("product", 0) // 100

        item = {
            "Ссылка на товар": f"https://www.wildberries.ru/catalog/{nm}/detail.aspx",
            "Артикул": nm,
            "Название": p.get("name", ""),
            "Цена": price,
            "Описание": card.get("description", "") if card else "",
            "Изображения": get_image_urls(nm, p.get("pics", 1)),
            "Характеристики": format_options(card.get("options", [])) if card else "",
            "Название селлера": p.get("supplier", ""),
            "Ссылка на селлера": f"https://www.wildberries.ru/seller/{p.get('supplierId', '')}",
            "Размеры": ", ".join(size_names),
            "Остатки": p.get("totalQuantity", 0),
            "Рейтинг": p.get("reviewRating", 0),
            "Количество отзывов": p.get("feedbacks", 0),
            "Страна производства": get_country(card.get("options", [])) if card else "",
        }

        data.append(item)

    return data


if __name__ == "__main__":
    logging.info(f"запуск парсера, запрос: {QUERY}")

    token = get_token()
    if not token:
        logging.error("не удалось получить токен")
        exit(1)

    logging.info("поиск товаров")
    products = search_products(QUERY, token, max_pages=10)
    logging.info(f"найдено {len(products)} товаров")

    if not products:
        logging.error("ничего не найдено")
        exit(1)

    logging.info("сбор данных по карточкам")
    data = collect_data(products)

    df = pd.DataFrame(data)
    df.to_excel("palto_full.xlsx", index=False)
    logging.info(f"сохранено palto_full.xlsx ({len(df)} товаров)")

    df_filtered = df[
        (df["Рейтинг"] >= 4.5) &
        (df["Цена"] <= 10000) &
        (df["Страна производства"].str.lower().str.contains("росси", na=False))
    ]

    df_filtered.to_excel("palto_filtered.xlsx", index=False)
    logging.info(f"сохранено palto_filtered.xlsx ({len(df_filtered)} товаров)")

    logging.info("готово")
