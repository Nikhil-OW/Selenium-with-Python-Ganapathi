import string

import openpyxl
import csv
import json

from faker.generator import random
from openpyxl import load_workbook
from faker import Faker


class ExcelReader:

    def generate_and_write_excel(self,file_path, sheet_name):
        fake = Faker()
        wb = load_workbook(file_path)
        sheet = wb[sheet_name]

        headers = [cell.value for cell in sheet[1]]  # first row (header)

        for row in sheet.iter_rows(min_row=2):
            row_data = {}

            for col_idx, cell in enumerate(row):
                column_name = headers[col_idx]

                if column_name == "firstname":
                    value = fake.first_name()
                    cell.value = value

                elif column_name == "lastname":
                    value = fake.last_name()
                    cell.value = value

                elif column_name == "email":
                    #value = fake.email()
                    random_text = fake.word()  # or fake.name(), fake.user_name(), etc.
                    value = f'autotest{random_text}@gmail.com'
                    cell.value = value

                elif column_name == "empid":
                    #value = fake.random_int(min=1000, max=9999)
                    letters = ''.join(random.choices(string.ascii_uppercase, k=2))  # e.g., TH
                    numbers = random.randint(1000, 9999)  # e.g., 234
                    value= f"{letters}{numbers}"
                    cell.value = value

                # Leave other columns as is (location, address, etc.)

        wb.save(file_path)






    def read_excel_data(self,file_path, sheet_name):
        workbook = openpyxl.load_workbook(file_path)
        sheet = workbook[sheet_name]  # select specific sheet

        data = []
        for row in sheet.iter_rows(min_row=2,max_row=sheet.max_row,values_only=True):
            data.append(row)

        return data

    def read_specific_columns(self,file_path, sheet_name, required_columns):
        wb = load_workbook(file_path)
        sheet = wb[sheet_name]

        headers = [cell.value for cell in sheet[1]]

        # Get index of required columns
        col_indexes = [headers.index(col) for col in required_columns]

        data = []
        for row in sheet.iter_rows(min_row=2, values_only=True):
            filtered_row = [row[i] for i in col_indexes]
            data.append(tuple(filtered_row))

        return data



    def read_csv_file_data_login1(self,file_path):
        data = []
        with open(file_path, newline='') as file:
            reader = csv.DictReader(file)
            for row in reader:
                data.append((row['username'], row['password']))
        return data

    def read_csv_file_data_login(self,file_path):
        data = []
        with open(file_path, newline='') as file:
            reader = csv.DictReader(file)
            for row in reader:
                data.append(row)
        return data


    # If I have more coloums to read and get the data we can use this methos=d and we need to pass the colomn name
    def read_csv_data(self,file_path):
        data = []
        with open(file_path, newline='') as file:
            reader = csv.DictReader(file)
            for row in reader:
                # Create tuple with all 7 columns
                data.append((
                    row['username'],
                    row['password'],
                    row['email'],
                    row['first_name'],
                    row['last_name'],
                    row['age'],
                    row['city']
                ))
        return data

    def read_json_users(self,file_path):
        """Read JSON file and return the list inside 'users'"""
        with open(file_path, "r") as f:
            data = json.load(f)
        return data["manage"]  # <-- extract the 'manage' list