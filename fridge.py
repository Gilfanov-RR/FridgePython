from abc import ABC, abstractmethod
import os
import json

locations = ["Верхняя полка", "Средняя полка", "Нижняя полка", "Ящик для овощей", "Полка на дверце"]

class Product():
    def __init__(self, title, quantity, location):
        self.title = title
        self.quantity = quantity
        self.location = location
    def __str__(self):
        return f"Продукт: {self.title}, количество: {self.quantity}, расположение: {self.location}"

class ABCFunctionFridge(ABC):
    @abstractmethod
    def add_product(self, product): 
        pass
    @abstractmethod
    def delete_product(self, title_product, quantity_delete, location):
        pass
    @abstractmethod
    def move_product(self, location1, location2, quantity_move):
        pass
    @abstractmethod
    def find_product_title(self, title_product):
        pass
    @abstractmethod
    def find_product_location(self, location):
        pass
    @abstractmethod
    def display_product(self):
        pass

class ABCFunctionData(ABC):
    @abstractmethod
    def save_data(self):
        pass
    @abstractmethod
    def load_data(self):
        pass

class JSONData(ABCFunctionData):
    def save_data(self, product_list, filename):
        data_save = [{
            "title": p.title,
            "quantity": p.quantity,
            "location": p.location
        }   for p in product_list
        ]
        try:
            with open(filename, "w") as file:
                json.dump(data_save, file)
            print("Файл сохранен")
        except:
            print("Ошибка при сохранении файлов")
    def load_data(self, filename):
        try:
            with open(filename, "r") as file:
                data_list = json.load(file)
            product_list = [ Product(p["title"],p["quantity"],p["location"]) for p in data_list]
            print("Данные загружены")
            return product_list
        except:
            print("Ошибка при загрузке данных")
            return []

class FunctionFridge(ABCFunctionFridge):
    def __init__(self,data_logic):
        self.products =  []
        self.data_logic = data_logic
    def add_product(self, product):
        flag_location = False
        if not isinstance(product, Product):
            raise TypeError("Объект должен быть экземпляром класса Product")
        for l in locations:
            if product.location.lower() == l.lower():
                flag_location = True
                break
        if not flag_location:
            print(f"Место {product.location} не существует в холодильнике")
            return
        for p in self.products:
            if p.title.lower() == product.title.lower() and p.location.lower() == product.location.lower():
                p.quantity += product.quantity
                print(f"Количество продукта {product.title} обновлено, стало {p.quantity}")
                return
        self.products.append(product)
        print ("Продукт добавлен")
    def delete_product(self, title_product, quantity_delete, location):
        for p in self.products:
            if p.title.lower() == title_product.lower() and p.location.lower() == location.lower():
                if quantity_delete >= p.quantity:
                    self.products.remove(p)
                    print (f"Продукт {p.title} удален")
                else:
                    p.quantity -= quantity_delete
                    print (f"Часть продукта {p.title} удалена, осталось {p.quantity}")
                return
        print ("Продукт не найден")
    def move_product(self, title_move, location1_move, location2_move, quantity_move):
        flag_location1 = False
        flag_location2 = False
        for l in locations:
            if location1_move == l.lower():
                flag_location1 = True
            elif location2_move == l.lower():
                flag_location2 = True
        if not flag_location1:
            print(f"Места {location1_move} не существует")
            return
        if not flag_location2:
            print(f"Места {location2_move} не существует")
            return
        if location1_move == location2_move:
            print("Указаны два одинаковых места")
            return
        loc1_product = None
        loc2_product = None
        for p in self.products:
            if p.title.lower() == title_move.lower() and p.location.lower() == location1_move.lower():
                loc1_product = p
                break
        if not loc1_product:
            print(f"{title_move} не найдено в {location1_move}")
            return
        for p in self.products:
            if p.title.lower() == title_move.lower() and p.location.lower() == location2_move.lower():
                loc2_product = p
                break
        if loc2_product:
            loc2_product.quantity += quantity_move
            print(f"Продукт {title_move} перемещен из {location1_move} в {location2_move}, количество {loc2_product.quantity}")
        else:
            new_product = Product(title_move, quantity_move, location2_move)
            self.products.append(new_product)
            print(f"Продукт {title_move} перемещен из {location1_move} в {location2_move}, количество {new_product.quantity}")
        loc1_product.quantity -= quantity_move
        if loc1_product.quantity <= 0:
            self.products.remove(loc1_product)
            return
    def find_product_title(self, title_product):
        flag_find = False
        for product in self.products:
            if product.title.lower() == title_product.lower():
                flag_find = True
                print (product)
        if not flag_find:
            print(f"Продукт {title_product} не найден")
    def find_product_location(self, location_find):
        flag_location = False
        for l in locations:
            if location_find == l.lower():
                flag_location = True
        if not flag_location:
            print(f"Места {location_find} не существует")
            return
        flag_find = False
        for product in self.products:
            if product.location.lower() == location_find.lower():
                flag_find = True
                print (product)
        if not flag_find:
            print(f"Место {location_find} пустое")
            return
    def display_product(self):
        if not self.products:
            print("Холодильник пуст")
            return
        print("Полный список продуктов в холодильнике:")
        for product in self.products:
            print(product)
    def save_data(self):
        self.data_logic.save_data(self.products,"fridge_data.json")
    def load_data(self):
        self.products = []
        self.products.extend(self.data_logic.load_data("fridge_data.json"))
class Fridge():
    def __init__(self, fridge_logic):
        self.fridge_logic = fridge_logic
    def add(self, product):
        self.fridge_logic.add_product(product)
    def delete(self, title_product, quantity, location):
        self.fridge_logic.delete_product(title_product, quantity, location)
    def move(self, title_product, location1, location2, quantity):
        self.fridge_logic.move_product(title_product, location1, location2, quantity)
    def find_name(self, title_product):
        self.fridge_logic.find_product_title(title_product)
    def find_location(self, location):
        self.fridge_logic.find_product_location(location)
    def display(self):
        self.fridge_logic.display_product()
    def save(self):
        self.fridge_logic.save_data()   
    def load(self):
        self.fridge_logic.load_data()

fridge_logic = FunctionFridge(JSONData())
my_fridge = Fridge(fridge_logic)

def get_str(text_output):
    while True:
        user_input = input(text_output)
        if user_input.split():
            return user_input
        else:
            print("Введена пустая строка!")

def get_int(text_output):
    while True:
        user_input = input(text_output)
        try:
            number = int(user_input)
            if number <=0:
                print("Число должно быть больше 0")
                continue
            else:
                return number
        except ValueError:
            print ("Неверный ввод, введите целое число")    

def main():
    while True:
        print("-" * 15)
        print("Список действий")
        print("1. Добавить продукт")
        print("2. Удалить продукт")
        print("3. Переместить продукт")
        print("4. Найти продукт по названию")
        print("5. Найти продукт на полке")
        print("6. Список продуктов")
        print("7. Сохранить JSON")
        print("8. Загрузить JSON")
        print("9. Выход")
        print("-" * 15)
        choice = (input("Введите номер действия: "))
        if choice == "1":
            os.system('cls')
            title_add = get_str("Введите название продукта: ")
            quantity_add = get_int("Введите количество продукта: ")
            location_add = get_str("Введите куда поместить продукт(верхняя полка, средняя полка, нижняя полка, ящик для овощей, полка на дверце): ")
            os.system('cls')
            my_fridge.add(Product(title_add, quantity_add, location_add))
        elif choice == "2":
            os.system('cls')
            title_delete = get_str("Введите название продукта: ")
            quantity_delete = get_int("Введите количество продукта: ")
            location_delete = get_str("Введите откуда удалить продукт(верхняя полка, средняя полка, нижняя полка, ящик для овощей, полка на дверце): ")
            os.system('cls')
            my_fridge.delete(title_delete, quantity_delete, location_delete)
        elif choice == "3":
            os.system('cls')
            title_move = get_str("Введите название продукта: ")
            location1_move = get_str("Введите место откуда переместить продукт(верхняя полка, средняя полка, нижняя полка, ящик для овощей, полка на дверце): ")
            location2_move = get_str("Введите место куда переместить продукт(верхняя полка, средняя полка, нижняя полка, ящик для овощей, полка на дверце): ")
            quantity_move = get_int("Введите количество продукта: ")
            os.system('cls')
            my_fridge.move(title_move,location1_move,location2_move,quantity_move)
        elif choice == "4":
            os.system('cls')
            title_find = get_str("Введите название продукта: ")
            os.system('cls')
            my_fridge.find_name(title_find)
        elif choice == "5":
            os.system('cls')
            location_find = get_str("Введите место(верхняя полка, средняя полка, нижняя полка, ящик для овощей, полка на дверце): ")
            os.system('cls')
            my_fridge.find_location(location_find)
        elif choice == "6":
            os.system('cls')
            my_fridge.display()
        elif choice == "7":
            os.system('cls')
            my_fridge.save()
        elif choice == "8":
            os.system('cls')
            my_fridge.load()
        elif choice == "9":
            break
        else:
            os.system('cls')
            print("Указан неверный номер действия")
if __name__ == "__main__":
    main()
