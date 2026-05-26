class Bank:
    def __init__(self):
        self.__balance=0 
    
    def deposite(self,amount):
        self.__balance +=amount

    def show(self):
        print(self.__balance)

b=Bank()
b.deposite(4000)
b.show()