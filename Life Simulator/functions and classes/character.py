import random
import time

class CharacterStats:
    def __init__(self, egoism: float = 0.0, collectivism: float = 0.0):
        self.egoism: float = egoism
        self.collectivism: float = collectivism

    def updata_stats(self, action_type: str, value: float):
        if action_type == 'self':
            self.egoism += value
            self.collectivism -= value//2
            if self.egoism >= 50:
                print('Не забывайте о семье!')
            elif self.egoism == 100:
                print('Вы полный эгоист.')
            else:
                print('Ваш эгоизм стремительно поднимается.')
        elif action_type  == 'family':
            self.collectivism += value
            self.egoism -= value//2
            if self.collectivism  >= 50:
                print('Старайтесь не забывать о себе')
            elif self.collectivism == 100:
                [print(char, end="", flush=True) or time.sleep(0.1) for char in 'Вы полностью забыли о себе.']
            else:
                print('Ваш коллективизм стремительно растёт.')
    

class FinanceManager:
    def __init__(self, money: int = 55000, price = float, summa = list):
        self.money: int = money
        self.price: float = price
        self.summa: list = summa
    
    def buy_product(self, product_type: str, value: float, location_type: str):
        if location_type == 'shop':
            def shop(func):
                def wrappper():
                    print('Добрый день, возьмите корзину для товаров...')
                    func()
                    print(f'Давайте, пробью вши покупки... С вас {self.summa}...')
                    if self.money < sum.price:
                        print('Вам не хватает денег. Оформлять возврат или потом занесетё?')