import json
from pathlib import Path
from flask import session

BASE_DIR = Path(__file__).resolve().parent
CONFIG_PATH = BASE_DIR / 'data'


with open(CONFIG_PATH/'query_data'/'query_config.json', 'r', encoding='utf-8') as file:
    QUERY_CONFIG = json.load(file)
    keys_list = list(QUERY_CONFIG.keys())

with open(CONFIG_PATH/'query_data'/'query_form.json', 'r', encoding='utf-8') as file:
    QUERY_FORM = json.load(file)

with open(CONFIG_PATH/'query_data'/'query_result.json', 'r', encoding='utf-8') as file:
     QUERY_RESULT = json.load(file)

with open(CONFIG_PATH / 'query_data' / 'query_access.json', 'r', encoding='utf-8') as file:
    QUERY_ACCESS = json.load(file)

with open(CONFIG_PATH / 'ignore_config' / 'cache_config.json', 'r', encoding='utf-8') as file:
    CACHE_CONFIG = json.load(file)



CONFIG_PATH = BASE_DIR / 'data' / 'plan_data'

with open(CONFIG_PATH/'plan_query_config.json', 'r', encoding='utf-8') as file:
    PLAN_QUERY = json.load(file)

with open(CONFIG_PATH/'plan_query_result.json', 'r', encoding='utf-8') as file:
    PLAN_RESULT = json.load(file)

with open(CONFIG_PATH/'plan_query_form.json', 'r', encoding='utf-8') as file:
    PLAN_FORM = json.load(file)

with open(CONFIG_PATH/'plan_process_form.json', 'r', encoding='utf-8') as file:
    PLAN_PROCESS = json.load(file)

with open(CONFIG_PATH/'business_plan_access.json', 'r', encoding='utf-8') as file:
    PLAN_ACCESS = json.load(file)


CONFIG_PATH = BASE_DIR / 'data' / 'report_data'

with open(CONFIG_PATH/'report_config.json', 'r', encoding='utf-8') as file:
    REPORT_CONFIG = json.load(file)

with open(CONFIG_PATH/'report_access.json', 'r', encoding='utf-8') as file:
    REPORT_ACCESS = json.load(file)
    with open(CONFIG_PATH / 'report_result.json', 'r', encoding='utf-8') as file:
        REPORT_RESULT = json.load(file)



ACCESS = QUERY_ACCESS | PLAN_ACCESS | REPORT_ACCESS