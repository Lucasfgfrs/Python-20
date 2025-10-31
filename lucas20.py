# Polimorfismo

class Animal:
    def falar(self):
        print('Som dos animais')

class cahorro(Animal):
    def falar(self):
        print('AU AU AU')

class gato(Animal):
    def falar(self):
        print('MIAU MIAU MIAU')

lista_dos_animais =[cahorro(), gato()]

for i in lista_dos_animais:
    i.falar()