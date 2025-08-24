from google.oauth2.service_account import Credentials
import gspread
import json

def authentication(api_key_file_json):
    try:
        scopes=[
            "https://www.googleapis.com/auth/drive",
            "https://www.googleapis.com/auth/spreadsheets"]

        # Chargement des identifiants
        creds = Credentials.from_service_account_file(
            api_key_file_json,
            scopes=scopes)

    except Exception as e:
        print(f"Authentification échoué: {e}")
        exit() # stop program if authentication fail
    else:
        return creds


def get_worksheet(secret_key, sheet_id, worksheet_name):
    auth = authentication(secret_key)
    client = gspread.authorize(auth)
    sheet = client.open_by_key(sheet_id)
    work_sheet = sheet.worksheet(worksheet_name)
    return work_sheet


def get_worksheet_records(secret_key, sheet_id:str, worksheet_name:str):
    ws = get_worksheet(secret_key, sheet_id, worksheet_name)
    records = ws.get_all_records()
    return records


def add_row_to_worksheet(secret_key, sheet_id:str, worksheet_name:str, values:list):
    ws = get_worksheet(secret_key, sheet_id, worksheet_name)
    ws.append_row(values, value_input_option="USER_ENTERED")


def get_raw_values(columns:list)->list:
    new_row_values = []
    column_index=0

    while len(columns) > column_index:
        col_name = columns[column_index]['name']
        col_options = columns[column_index].get('options')

        if col_options is not None:
            op_index = 0
            print(f"Selectionner une options:")
            for _ in col_options:
                print(f'{op_index}. {col_options[op_index]}')
                op_index += 1
        inp = input(f"{col_name}: ")
        if col_options is not None:
            inp = col_options[int(inp)]

        new_row_values.append(inp)
        column_index += 1
    return new_row_values


def get_help():
    with open('conf.json', 'r', encoding="utf-8") as conf:
        conf_data = json.load(conf)
        feuilles = conf_data['feuilles']
        keys = feuilles.keys()
        for k in keys:
            print(f"#{k} {feuilles[k]['desc']}")


def add_row(sheet_number:str):
    if sheet_number == "0":
        get_help()


    with open('conf.json', 'r', encoding="utf-8") as conf:
        conf_data = json.load(conf)
        if sheet_number not in conf_data['feuilles'].keys():
            if sheet_number != '0':
                print("Veuillez séléctionner un numéro ci-dessus.")
        else:
            feuille = conf_data['feuilles'][sheet_number]
            columns = feuille['columns']
            new_row = get_raw_values(columns)
            add_row_to_worksheet('gdriver_secret_key.json', feuille['sheet_id'], feuille['sheet_name'], new_row)
