import requests
from bs4 import BeautifulSoup
from database.db import *


class CarParser:

    cars_cache = {}

    def __normalize_text(self, bad_text):
        text = (
            bad_text
            .replace('\xa0', '')
            .replace(' ', '')
        )

        return text

    def __normalize_info(self, info_tags):
        info = []

        for i in info_tags:
            info.append(i.text)

        info_text = ' '.join(info)

        if 'км' in info_text:
            info_text = info_text.split(', ')
            info_auto = info_text[:-1]
            mileage = info_text[-1]
            return ', '.join(info_auto), mileage
        else:
            return info_text

    def __get_cars(self, url):

        response = requests.get(url)

        soup = BeautifulSoup(response.text, 'html.parser')
        cars = soup.find_all('div', attrs={'data-ftid': 'bulls-list_bull'})

        return cars


    def __get_name_price_info(self, car):
        name = car.find('h3').text
        price = car.find('span', attrs={'data-ftid': 'bull_price'}).text.strip()
        info_tags = car.find('div', attrs={'data-ftid': 'component_inline-bull-description'})
        info = info_tags.find_all('span')

        return name, price, info

    def format_one_car(self, title, data):
        price = f"{int(data['price']):,}".replace(",", " ")
        mileage = data.get('mileage', '0 км')

        return (
            f"🚗 <b>{title}</b>\n"
            f"💰 <i>{price} ₽</i>\n"
            f"⚙️ {data['info']}\n"
            f"📏 Пробег: {mileage}\n"
            f"🔗 {data['link']}"
        )

    def get_top_cars(self):

        top_cars = {}

        cars = self.__get_cars(url='https://auto.drom.ru/krasnoyarsk/new/all/')

        i = 0
        while len(top_cars) != 3:
            name, price, info = self.__get_name_price_info(cars[i])
            link = cars[i].find('a').get('href')
            top_cars[name] = {
                'price': self.__normalize_text(price),
                'info': self.__normalize_info(info),
                'link': link
            }
            car_id = add_car(name, self.__normalize_text(price), self.__normalize_info(info), '0', link)
            top_cars[name]['id'] = car_id
            i += 1
        return top_cars

    def get_cars_with_mileage(self):
        cars_with_mileage = {}

        cars = self.__get_cars(url='https://auto.drom.ru/krasnoyarsk/used/all/#tabs')

        i = 0
        while len(cars_with_mileage) != 10:
            name, price, info = self.__get_name_price_info(cars[i])
            car_info, mileage = self.__normalize_info(info)
            link = cars[i].find('a').get('href')
            cars_with_mileage[name] = {
                'price': self.__normalize_text(price),
                'info': car_info,
                'mileage': mileage,
                'link': link
            }
            car_id = add_car(name, int(self.__normalize_text(price)), car_info, mileage, link)
            cars_with_mileage[name]['id'] = car_id
            i += 1
        return cars_with_mileage


    def get_cars_without_mileage(self):

        cars_without_mileage = {}

        cars = self.__get_cars(url='https://auto.drom.ru/krasnoyarsk/new/all/')

        i = 0
        while len(cars_without_mileage) != 10:
            name, price, info = self.__get_name_price_info(cars[i])
            link = cars[i].find('a').get('href')
            cars_without_mileage[name] = {
                'price': self.__normalize_text(price),
                'info': self.__normalize_info(info),
                'link': link
            }
            i += 1
            car_id = add_car(name, int(self.__normalize_text(price)), self.__normalize_info(info), '0', link)
            cars_without_mileage[name]['id'] = car_id
        return cars_without_mileage


parser = CarParser()


