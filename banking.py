class AtmMachine:
    def __init__(self):
        self.pin = ""
        self.balance = 0.00
        self.manu()

    def manu(self):
        user_input = input(""
                           "Hi How can i help you?\n"
                           "1. Press 1 to create pin\n"
                           "2. Press 2 to change pin\n"
                           "3. Press 3 to check balance\n"
                           "4. Press 4 to withdrow\n"
                           "5. press another to exit\n")

        if user_input == "1":
            self.pin_create()

        elif user_input == "2":
            self.pin_change()

        elif user_input == "3":
            self.check_balance()

        elif user_input == "4":
            self.withdrow_balance()


        else :
            exit()

    def pin_create(self):
        user_pin = (input("Create 4 digit pin: "))
        self.pin = user_pin

        if self.balance >= 100:
            pass

        else:
           user_balance = int(input("Diposite some money, your balane is less than 100 tk. Enter balance: "))
           self.balance = user_balance

        print("Your pin is created sucessfully")
        self.manu()

    def pin_change(self):
        old_pin = input("Enter your old pin: ")

        if old_pin == self.pin:
            new_pin = input("Enter new pin: ")
            print("Pin created suessfully")
            self.manu()
        else:
            print("Invalid pin")
            self.manu()


    def check_balance(self):
        user_pin = input("Enter your pin: ")
        if user_pin == self.pin:
            print(f"************************************\n"
                  f"** Your balance is {self.balance}        **\n"
                  f"************************************\n")
            self.manu()
        else:
            print("Incorret pin")
            self.manu()

    def withdrow_balance(self):
        user_pin = input("Enter your pin: ")
        if user_pin == self.pin:
            amount = int(input("Enter your amount: "))
            if amount <= self.balance:
                self.balance = self.balance - amount
                print(f"You have withdro {amount}. Your balance is {self.balance}")
            else:
                print("insafisiyent blalnce")
            self.manu()
        else:
            print("incorrect pin")
            self.manu()





a = AtmMachine()