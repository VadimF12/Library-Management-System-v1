import json
import os
from models import Book, Reader, Loan


def load_data(file_name, type_data):
    if not os.path.exists(file_name):
        return []

    try:
        with open(file_name, 'r', encoding='utf-8') as f:
            data = json.load(f)

        result = []
        for item in data:
            if type_data == "book":
                result.append(Book(**item))
            elif type_data == "reader":
                result.append(Reader(**item))
            elif type_data == "loan":
                result.append(Loan(**item))
        return result
    except (json.JSONDecodeError, Exception):
        return []


def save_data(file_name, objects_list):
    data_to_save = [obj.to_dict() for obj in objects_list]
    with open(file_name, 'w', encoding='utf-8') as f:
        json.dump(data_to_save, f, ensure_ascii=False, indent=4)