class Tour:
    def init(self, id, price, days):
        self.__id = id   ## уникальный номер тура
        self.__price = price ## цена тура
        self._is_booked = False  ## тур забронирован или нет
        self._client = None # кто купил тур
        self._days = days  # длительность тура
    
    @property
    def id(self):
        return self.__id
    
    @property #Свойства-позволяют обращаться к функции как к обычной переменной,но при этом можно добавить логику
    def price(self):
        return self.__price
    
    @price.setter
    def price(self, value):
        if value>=5000:
            self.__price = value
        else:
            print("цена не может быть ниже 5000 сом")


    def book(self, client): #бронирует тур, делает его недоступным
         # если тур свободен и клиент оплатил
        if not self._is_booked and client.pay(self.__price):
            self._is_booked = True
            self._client = client
            return True
        return False

    def cancel_booking(self): #отменяет бронь, делает тур доступным
        self._is_booked = False
        self._client = None 

    def info(self): 
        status = "Забронирован" if self._is_booked else "Доступен"
        client_name = self._client.name if self._client else "-"
        return f"Тур №{self.id}: {self.price} сом, {self._days} дней, {status}, клиент: {client_name}"
    
class Client:
    def init(self, name, balance):
        self.name = name
        self.balance = balance

    def pay(self, amount):
        if self.balance >= amount:
            self.balance -= amount
            return True
        else:
            print(f"{self.name}, недостаточно денег для оплаты тура")
            return False

    def add_balance(self, amount):
        self.balance += amount

    def info(self):
        return f"{self.name}, баланс: {self.balance} сом"


class Agency:
    def init(self, name):
        self.name = name 
        self.tours = [] 
        self._income = 0  #доход агентства
    def add_tour(self, tour): #добавляет новый тур;
        self.tours.append(tour)
    def show_available_tours(self): # показывает все свободные туры;
        for t in self.tours:
            if not t._is_booked:
                print(t.info())
    def book_tour(self, client, tour_id): #бронирует тур для клиента;
        for t in self.tours:
            if t.id == tour_id and not t._is_booked:
                if t.book(client):
                    self._income += t.price
                    print(f"{client.name} забронировал тур №{tour_id}")
                return
        print("Тур недоступен или не найден")
    def cancel_all_bookings(self): #отменяет все активные брони;
        for t in self.tours:
            t.cancel_booking()

    def show_status(self): #показывает состояние всех туров и текущую выручку.
        print(f"Агентство: {self.name}, доход: {self._income} сом")
        for t in self.tours:
            print(t.info())
 
# создаём агентство
a1 = Agency("Aichurok's Journey")
# создаём туры
t1 = Tour(1, 10000, 5)
t2 = Tour(2, 15000, 7)
# добавляем туры в агентство
a1.add_tour(t1)
a1.add_tour(t2)
# создаём клиента
c1 = Client("Malika", 20000)
# показываем доступные туры
print("\nСвободные туры:")
a1.show_available_tours()
# бронируем тур
a1.book_tour(c1, 1)
# проверяем статус агентства
print("\nСтатус агентства:")
a1.show_status()
# отменяем все брони
a1.cancel_all_bookings()
# снова проверяем статус
print("\nПосле отмены всех броней:")
a1.show_status()
