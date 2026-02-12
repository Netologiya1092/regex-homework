import csv
import re

with open("phonebook_raw.csv", encoding="utf-8") as f:
    rows = csv.reader(f, delimiter=",")
    contacts_list = list(rows)

header = contacts_list[0]
data = contacts_list[1:]
contact_dict = {}

for row in data:
    
    full_name = " ".join(row[:3]).split(" ")
    lastname = full_name[0]
    firstname = full_name[1]
    surname = full_name[2] if len(full_name) > 2 else ""

    organization = row[3]
    position = row[4]
    phone = row[5]
    email = row[6]

    
    phone_pattern = r"(\+7|8)?\s*\(?(\d{3})\)?[\s-]*(\d{3})[\s-]*(\d{2})[\s-]*(\d{2})(\s*\(?доб\.?\s*(\d+)\)?)?"
    
    if phone:
        
        phone = re.sub(phone_pattern, r"+7(\2)\3-\4-\5", phone)
        
        match_ext = re.search(r"доб\.?\s*(\d+)", row[5])
        if match_ext:
            
            phone += f" доб.{match_ext.group(1)}"

    
    key = (lastname, firstname)
    if key not in contact_dict:
        contact_dict[key] = [lastname, firstname, surname, organization, position, phone, email]
    else:
        res = contact_dict[key]
        # Если поле пустое, берем данные из текущей строки
        for i in range(2, 7):
            if not res[i]:
                res[i] = [lastname, firstname, surname, organization, position, phone, email][i]

result_list = [header] + list(contact_dict.values())

with open("phonebook.csv", "w", encoding="utf-8", newline="") as f:
    datawriter = csv.writer(f, delimiter=',')
    datawriter.writerows(result_list)

