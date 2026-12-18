import requests
from bs4 import BeautifulSoup

response = requests.get('https://skuratovcoffee.ru/kzn?srsltid=AY6E963Per8Gk_UMDSl1uybmPnw5KtzDjdsXvHQTl4JFt10ewLYRqSYe')
page = BeautifulSoup(response.text, "html5lib")

addresses = page.find_all('a', {'class': 't-card__link'})

if len(addresses) > 0:
    for address in addresses:
        print(address.string)