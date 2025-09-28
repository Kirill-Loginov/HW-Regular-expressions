from pprint import pprint
# читаем адресную книгу в формате CSV в список contacts_list
import csv
import re

with open("phonebook_raw.csv", encoding="utf-8") as f:
    rows = csv.reader(f, delimiter=",")
    contacts_list = list(rows)
    res_list = []
def names_moving():
    for i in contacts_list[1:]: # итерация по записям из CSV
        a = " ".join(i[:3]).split() # склеиваю все из полей lastname, firstname, surname и далее разбиваю в список
        i[0] = a[0] # записываю фамилию в нужное место
        i[1] = a[1] # аналогично с именем
        if len(a) == 3: # проверяю наличие фамилии в конкретной записи
            i[2] = a[2] # если есть - заполняю

def phone_number_formatting():
    # перевод телефонов в требуемый формат
    for i in contacts_list[1:]:  # итерация по записям из CSV
        text = i[5] # записываю номер телефона в переменную text
        pattern = r"(\+7|8)+\s*\(?(\d{3})\)?[-\s]*\s*(\d{3})[-\s]*(\d{2})[-\s]*(\d{2})\s?\(?(доб.)?\s?(\d+)?\)?"
        subst = r"+7(\2)\3-\4-\5 \6\7"
        i[5] = re.sub(pattern, subst, text).rstrip() # записываю номер телефона в нужном формате

def removing_duplicates():
# удаление дубликатов, итерация по начальному списку со 2-го элемента
    for column in contacts_list[1:]:
        last_name = column[0] # запись фамилии в переменную
        first_name = column[1] # запись имения в переменную
        for contact in contacts_list[1:]: # итерация по списку
            new_last_name = contact[0] # запись фамилии в другую переменную
            new_first_name = contact[1] # --- имени ----
            if last_name == new_last_name and first_name == new_first_name: # проверка на дубликат
                if column[2] == '': # сбор недостоющих данных с других строк
                    column[2] = contact[2]
                if column[3] == '':
                    column[3] = contact[3]
                if column[4] == '':
                    column[4] = contact[4]
                if column[5] == '':
                    column[5] = contact[5]
                if column[6] == '':
                    column[6] = contact[6]

        for contact in contacts_list: # добавление уникальных записей в новый список
            if contact not in res_list:
                res_list.append(contact)

if __name__ == '__main__':

    names_moving()
    phone_number_formatting()
    removing_duplicates()

    with open("phonebook.csv", "w", encoding="utf-8") as f:
      datawriter = csv.writer(f, delimiter=',')
      datawriter.writerows(res_list)