import requests

cookies = {
    '_wbauid': '3355944121741121751',
    '_cp': '1',
    'x_wbaas_token': '1.1000.478c3a84b4db495bacf6a0018d8f070b.MHw5NC4xOS4yMzMuMTV8TW96aWxsYS81LjAgKFdpbmRvd3MgTlQgMTAuMDsgV2luNjQ7IHg2NCkgQXBwbGVXZWJLaXQvNTM3LjM2IChLSFRNTCwgbGlrZSBHZWNrbykgQ2hyb21lLzE0My4wLjAuMCBTYWZhcmkvNTM3LjM2fDE3Njk4NzEzMTR8cmV1c2FibGV8MnxleUpvWVhOb0lqb2lJbjA9fDB8M3wxNzY5MjY2NTE0fDE=.MEUCIBA0EOJTW46JSzdROL/oqF4dpYPxdsN8jM8glL4LlHnBAiEAp7p0bAK6CWoVlDLeRQjpHglX+TqnFyecHzR2Ul2IlaY=',
    'wbx-validation-key': 'e4781a22-88c3-4cea-a8c9-afeca56ae376',
    'routeb': '1769507785.812.62.755217|28979c6168ec4738f0fcb8539a6d5f12',
    '_wbauid': '9333916491769507891',
}

headers = {
    'accept': '*/*',
    'accept-language': 'ru-RU,ru;q=0.9,en-US;q=0.8,en;q=0.7',
    'authorization': 'Bearer eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Njk1MDc3ODUsInVzZXIiOiIxMDIyMTc4NTkiLCJzaGFyZF9rZXkiOiIxNyIsImNsaWVudF9pZCI6IndiIiwic2Vzc2lvbl9pZCI6IjU0YWRmZGZlMDYzODQwMTQ4NjRkYzU3NGJjYmUxNmU2IiwicGhvbmUiOiJhQ0ZlN0FXMlV1WGx4dktENDlJQVNnPT0iLCJ2YWxpZGF0aW9uX2tleSI6ImQ2OTJkNzgyZTczYTZlODZjMmNkNWExYTEzOTFlODgyOTliOTY2NDYxODY1NGRjYTNiYzU2YTA2OGEwMjgyYTgiLCJ1c2VyX3JlZ2lzdHJhdGlvbl9kdCI6MTY3NzI2NTE3NywidmVyc2lvbiI6Mn0.fiE8TliZ1XBkECNQl9MfMmMGYXR0HHS4wHoO-xUilXv9WBHBCTTH3KAfHcjAOmvBDLffiUx_5nbbc2WLzKMboyobaTBGCzPD2LihpMWZubuFnpGIL64XanUgio6MHtJD-wI_nbj3Z8Gr3n_PqzPOZrA28YLmiadv4OXeytzCmQcMCea6Wb9j714aPkT3SP1zlQlwuQAe86YewSyPiHomy7aYJDttStMgAlbUXZH89otvuEgThSu7RhuOCxwVwe6UF5RoGLj8ZfIi-_f8OXbd7qckiVnlTwrPIb9xsO0p31jhkWTkbjxnZodZwWD10WpyB1TIvM574j13_8hThYU6Ng',
    'deviceid': 'site_b1a1cfa0fb964f2a86d449f20bec4dcb',
    'priority': 'u=1, i',
    'referer': 'https://www.wildberries.ru/catalog/0/search.aspx?search=%D0%BF%D0%B0%D0%BB%D1%8C%D1%82%D0%BE%20%D0%B8%D0%B7%20%D0%BD%D0%B0%D1%82%D1%83%D1%80%D0%B0%D0%BB%D1%8C%D0%BD%D0%BE%D0%B9%20%D1%88%D0%B5%D1%80%D1%81%D1%82%D0%B8',
    'sec-ch-ua': '"Not(A:Brand";v="8", "Chromium";v="144", "Google Chrome";v="144"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-origin',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36',
    'x-queryid': 'qid335594412174112175120260127142848',
    'x-requested-with': 'XMLHttpRequest',
    'x-spa-version': '13.20.2',
    'x-userid': '102217859',
}

params = {
    'ab_testing': 'false',
    'appType': '1',
    'autoselectFilters': 'false',
    'curr': 'rub',
    'dest': '-1205337',
    'hide_dtype': '9',
    'hide_vflags': '4294967296',
    'inheritFilters': 'false',
    'lang': 'ru',
    'query': 'пальто из натуральной шерсти',
    'resultset': 'catalog',
    'spp': '30',
    'suppressSpellcheck': 'false',
    'uclusters': '2',
}

response = requests.get(
    'https://www.wildberries.ru/__internal/search/exactmatch/ru/common/v18/search',
    params=params,
    cookies=cookies,
    headers=headers,
)

print(response.status_code)
print(response.json())




url для поиска:
https://www.wildberries.ru/__internal/search/exactmatch/ru/common/v18/search



GET https://www.wildberries.ru/__internal/search/exactmatch/ru/common/v18/search?appType=1&curr=rub&dest=-1205337&lang=ru&query=пальто&resultset=catalog&page=1


нужна кука x_wbaas_token иначе 498 ошибка


{
  "metadata": {},
  "products": [
    {
      "id": 412325396,
      "name": "Пальто черное весна-осень длинное",
      "supplier": "Giulia Rosetti",
      "supplierId": 39919,
      "pics": 17,
      "reviewRating": 4.9,
      "feedbacks": 623,
      "totalQuantity": 41,
      "sizes": [
        {
          "name": "42",
          "price": {"product": 1546400}
        }
      ]
    }
  ]
}


цена в копейках



https://basket-04.wbbasket.ru/vol4123/part412325/412325396/info/ru/card.json

{
  "description": "Пальто женское...",
  "options": [
    {"name": "Страна производства", "value": "Россия"},
    {"name": "Состав", "value": "Шерсть 80%"}
  ],
  "selling": {
    "supplier_name": "Giulia Rosetti"
  }
}



картинки
https://basket-{basket}.wbbasket.ru/vol{vol}/part{part}/{артикул}/images/big/{номер}.webp

диапазоны:
0-143 -> 01
144-287 -> 02
288-431 -> 03
432-719 -> 04
720-1007 -> 05
1008-1061 -> 06
1062-1115 -> 07
1116-1169 -> 08
1170-1313 -> 09
1314-1601 -> 10
1602-1655 -> 11
1656-1919 -> 12
1920-2045 -> 13
2046-2189 -> 14
2190-2405 -> 15
2406+ -> 16

