class BaseProduct:
    def operation(self):
        pass


class Product1(BaseProduct):
    def operation(self):
        return "{Result of the ConcreteProduct1}"


class Product2(BaseProduct):
    def operation(self):
        return "{Result of the ConcreteProduct2}"


class BaseCreator:
    def create_product(self):
        pass

    def some_work(self):
        my_product = self.create_product()
        result = "Создатель: Код того же создателя, который только что работал с " + my_product.operation()
        return result


class MyCreator1(BaseCreator):
    def create_product(self):
        return Product1()


class MyCreator2(BaseCreator):
    def create_product(self):
        return Product2()


def client_code(obj):
    print("Клиент: Я не знаю о классе создателя, но он все еще работает.")
    print(obj.some_work(), end="")


if __name__ == "__main__":
    print("App: Launched with the ConcreteCreator1.")
    
    creator1 = MyCreator1()
    client_code(creator1)
    
    print("\n")

    print("App: Launched with the ConcreteCreator2.")
    
    creator2 = MyCreator2()
    client_code(creator2)