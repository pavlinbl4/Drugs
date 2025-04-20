import json

from loguru import logger

from get_html import get_html

DRUGS = [
    'ТРЕЛЕДЖИ ЭЛЛИПТА',
    'НОЗЕФРИН АЛЕРДЖИ',
    'Мометазон',

]

DRUGS_FULL_NAMES = [
    'ТРЕЛЕДЖИ ЭЛЛИПТА порошок для ингаляций дозированный 22+55+92 мкг/доза ингалятор пластиковый с 2 стрипами (30 доз) №1',
    'НОЗЕФРИН АЛЕРДЖИ спрей назальный дозированный 50 мкг/доза флакон 18 г (120 доз) №1',
    'Мометазон Сандоз® спрей назальный 50 мкг/доза флакон 10 г (60 доз)',

]

FAVORITE_DRUGS_SRORIES = [

]


def main():
    common_drug_store_addresses = []

    # find addresses for drug in DRUGS
    for drug in DRUGS:
        address_list = find_drug_in_store_api(drug)
        logger.debug(f"{drug} - Address: {address_list}")
        common_drug_store_addresses.append(address_list)

    # logger.debug(common_drug_store_addresses)
    # Находим пересечение всех списков
    common_elements = set(common_drug_store_addresses[0])
    for lst in common_drug_store_addresses[1:]:
        common_elements.intersection_update(lst)
    if len(common_elements) == 0:
        logger.info("No drugs in one place")
    else:
        for address_list in common_elements:
            logger.info(f"All drugs in {address_list}")


def find_drug_in_store_api(drug_name: str) -> list:
    drug_url = f'https://gorzdrav.spb.ru/_api/api/v2/medication/pharmacies/search?nom={drug_name}&isLgot=true&district=&drugStore='

    result = json.loads(get_html(drug_url))
    # logger.info(type(result))
    # logger.info(result.keys())
    # logger.info(result['success'])
    # logger.info(result['errorCode'])
    # logger.info(result['message'])
    # logger.info(result['stackTrace'])
    # logger.info(type(result['result']))
    # logger.info(len(result['result']))

    drug_store_list = []
    for item in result['result']:
        if item['drugName'] in DRUGS_FULL_NAMES and item['regionalCount']:
            drug_store_list.append(item['storeAddress'])

        # logger.info(item['storeAddress'])
        # logger.info(item['regionalCount'])
        # logger.info(item)
    return drug_store_list


if __name__ == '__main__':
    main()
    # print(find_drug_in_store_api("Мометазон"))
