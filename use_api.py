import json

from loguru import logger

from get_html import get_html

DRUGS = [
    # 'ТРЕЛЕДЖИ ЭЛЛИПТА',
    # 'НОЗЕФРИН АЛЕРДЖИ',
    # 'Мометазон',
    'Цетиризин',

]

DRUGS_FULL_NAMES = [
    'ТРЕЛЕДЖИ ЭЛЛИПТА порошок для ингаляций дозированный 22+55+92 мкг/доза ингалятор пластиковый с 2 стрипами (30 доз) №1',
    'НОЗЕФРИН АЛЕРДЖИ спрей назальный дозированный 50 мкг/доза флакон 18 г (120 доз) №1',
    'Мометазон Сандоз® спрей назальный 50 мкг/доза флакон 10 г (60 доз)',
    'Цетиризин капли для приема внутрь 10 мг/мл флакон 20 мл',

]

FAVORITE_DRUGS_STORES = [
    '175 Аптека',
    '214 Аптека',

]

BAD_DRUGS_STORES = [
    '097 Аптека',
    '232 Аптека',
    '111 Аптека',
    '189 Аптека',
]


class FindDrugs:
    def __init__(self, drugs, drug_stores, district):
        self.drugs = drugs  # drugs list to find
        self.drug_stores = drug_stores  # list of drug stores for search
        self.district = district  # list of district for search
        self.common_drug_store_addresses = []

    def find_drug_in_drug_store(self, drug_name):

        drug_url = f'https://gorzdrav.spb.ru/_api/api/v2/medication/pharmacies/search?nom={drug_name}&isLgot=true&district=&drugStore='
        result = json.loads(get_html(drug_url))

        drug_store_list = []
        for item in result['result']:
            # item is a dict with full information about drug and drug store
            if (item['drugName'] in DRUGS_FULL_NAMES
                    and item['regionalCount']  # number in regional
                    and item['storeName'] in FAVORITE_DRUGS_STORES):
                drug_store_list.append(item)

        return drug_store_list

    def find_all_drugs(self):
        # common_drug_store_addresses = []

        # find addresses for drug in DRUGS
        for drug in DRUGS:
            # list with dicts
            items_list = self.find_drug_in_drug_store(drug)
            store_address_list = [store['storeAddress'] for store in items_list]
            logger.debug(f"{drug} - Address: {store_address_list}")
            common_drug_store_addresses.append(store_address_list)
        return common_drug_store_addresses


    def find_all_drugs_in_one_place(self):
        # Находим пересечение всех списков
        common_elements = set(self.common_drug_store_addresses[0])
        for lst in common_drug_store_addresses[1:]:
            common_elements.intersection_update(lst)
        if len(common_elements) == 0:
            logger.info("No drugs in one place")
        else:
            for items_list in common_elements:
                logger.info(f"All drugs in {items_list}")






def main():
    common_drug_store_addresses = []

    # find addresses for drug in DRUGS
    for drug in DRUGS:
        # list with dicts
        items_list = find_drug_in_store_api(drug)
        store_address_list = [store['storeAddress'] for store in items_list]
        logger.debug(f"{drug} - Address: {store_address_list}")
        common_drug_store_addresses.append(store_address_list)

    # logger.debug(common_drug_store_addresses)
    # Находим пересечение всех списков
    common_elements = set(common_drug_store_addresses[0])
    for lst in common_drug_store_addresses[1:]:
        common_elements.intersection_update(lst)
    if len(common_elements) == 0:
        logger.info("No drugs in one place")
    else:
        for items_list in common_elements:
            logger.info(f"All drugs in {items_list}")


# function to find drug in the store
# def find_drug_in_store_api(drug_name: str) -> list:
#     drug_url = f'https://gorzdrav.spb.ru/_api/api/v2/medication/pharmacies/search?nom={drug_name}&isLgot=true&district=&drugStore='
#
#     result = json.loads(get_html(drug_url))
#
#     drug_store_list = []
#     for item in result['result']:
#         # item is a dict with full information about drug and drug store
#         if (item['drugName'] in DRUGS_FULL_NAMES
#                 and item['regionalCount']  # number in regional
#                 and item['storeName'] in FAVORITE_DRUGS_STORES):
#             drug_store_list.append(item)
#
#     return drug_store_list


if __name__ == '__main__':
    # main()
    # print(find_drug_in_store_api("ТРЕЛЕДЖИ ЭЛЛИПТА"))
