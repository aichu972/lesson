# Инкапсуляция - публичный
# _protected - защищены
# __private - приватный
#  Наследование

class Animal: 
    def __init__(self,name,age,color,gender):
        self.name = name
        self.age = age
        self.color = color
        self.gender = gender

        @property
        def age(self):
            return self.__age
    
        @age.setter
        def age(self,value):
           if value >0 and value <20:
            self.__age = value

    def info(self):
        print(f"{self.name} Возраст: {self.age} Цвет:{self.color} Пол:{self.gender}")
        
    def set_name(self, new_name):
        self.name = new_name
        return self.name
    
class Cat(Animal):# наследование/ дочерний класс Animal'a
    def mau(self):
        print("мяу-мяу")
    


class Dog(Animal):#наследование /дочерний класс Animal'a
    def gav(self):
        print("гав-гав")

#1) создайте метод info() для того красивого отображение информацию о животными
#2) создайте метод set_name() который изменяет имя животного

cat1 = Cat('Felix', 2,'рыжий',"самка")
dog1 = Dog('Bobik', 3,'черный',"самец")   
cat1.age = 12
print(cat1.age)                           
cat1.set_name('Gena')
dog1.set_name('Na')
cat1.info()
dog1.info()
cat1.mau()
dog1.gav()
   

class Product:
    def __init__(self,name,price,quantity):
        self.name = name
        self.price = price
        self.quantity = quantity
        






