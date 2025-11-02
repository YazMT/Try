class Bank:
    def info(self):
        self.name = input("\nEnter your Name:")
        self.id = int(input("\nEnter your ID:"))
        self.money = int(input("\nEnter your Balance"))

    def show_info(self):
        print("\nYour name is:", self.name)
        print("\nYour ID is:", self.id)
        print("\nYour Balance is:", self.money)
    
    def add_money(self):
        self.add = int(input("\nEnter the amount that you want to add:"))
        self.add += self.money 
        self.money = self.add
        print("\nYour balanc now is:", self.money)
    
    def withdrow(self):
            print("\nDo you want to withdrow?(y/n)")
            y = input("\nEnter y for yes:")
            while y == "y":
                self.WD = int(input("\nEnter the amount you want to withdrow:"))
                self.WD = self.money - self.WD
                self.money = self.WD
                print("\nYour balanc now is:", self.money)
                print("\nDo you want to continue?(y/n)")
                y = input("\nEnter y for yes:")

    
    def loan(self):
            if self.money > 100000:
                print("----- Welcom Ritch. -----")
                print("We can loan you :")
                self.x = int(input("Enter any amount you want:"))
                self.x += self.money
                self.money = self.x
                print("\nYour Balance is:", self.money)
                return
            elif self.money > 10000:
                print("--- Welcom. ---")
                print("We can loan you.")
                self.y = int(input("Enter any amount you want:"))
                self.y += self.money
                self.money = self.y
                print("\nYour Balance is:", self.money)
                return

            print("\nGet out you poor")
        
            



if __name__ == "__main__":
    b = Bank()
    b.info()
    b.show_info()
    b.add_money()
    b.withdrow()
    b.loan()



        
        