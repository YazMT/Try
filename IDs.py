from PIL import Image, ImageDraw, ImageFont

class IdCard:
    def __init__(self):
        self.name= input("\nEnter your name: ")
        self.ids = int(input("\nEnter your ID: "))
        self.image = "SS/IMG_8910.JPG"
        self.age = int(input("\nEnter your age: "))
    
    def show(self):
        print("\nYour name is: ", self.name)
        print("\nYour ID is: ", self.ids)
        self.image_path = Image.open(self.image)
        self.image_path.show()
        print("\nYour age is: ", self.age)
    
class IDManager:
    def __init__(self):
        self.cards = []
    
    def add_card(self, b):
        print("=" *40)
        print("Welcom to add IDs.")
        print("=" *40)
        self.cards.append(b)
    
    def search(self,b):
        for x in self.cards:
            if x.ids == b.ids:
                print(x.name, x.ids, x.image, x.age)


Id = IdCard()
Id.show()

Mang = IDManager()
Mang.add_card(Id)
Mang.search(Id)
#hello world