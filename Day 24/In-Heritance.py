'''
class WatsappV1():
    def messages(self):
        print("You can share messages")

class WhatsappV2(WatsappV1):
    def media(self):
        print("You can share images or videos")

vamshi=WatsappV1()
print("V1-vamshi")
vamshi.messages()

adarsh=WhatsappV2()
print("V2-adarsh")
adarsh.messages()
adarsh.media()





class  WatsappV1:
    def messages(self):
        print("You can share messages")

class WhatsappV2:
    def media(self):
        print("You can share images or videos")

class WatsappV3( WatsappV1,WhatsappV2):
    def links(self):
        print("You can share links")
    def documents(self):
        print("You can share the Documents")

vamshi=WatsappV1()
print("V1-vamshi")
vamshi.messages()

adarsh=WhatsappV2()
print("V2-adarsh")
adarsh.media()

nithish=WatsappV3()
print("V3 - Nithish")
nithish.messages()
nithish.media()
nithish.links()
nithish.documents()





class  WatsappV1:
    def messages(self):
        print("You can share messages")

class WhatsappV2(WatsappV1):
    def media(self):
        print("You can share images or videos")

class WatsappV3(WhatsappV2):
    def links(self):
        print("You can share links")
    def documents(self):
        print("You can share the Documents")

vamshi=WatsappV1()
print("V1-vamshi")
vamshi.messages()

adarsh=WhatsappV2()
print("V2-adarsh")
adarsh.media()
adarsh.messages()

nithish=WatsappV3()
print("V3 - Nithish")
nithish.messages()
nithish.media()
nithish.links()
nithish.documents()




class  WatsappV1:
    def messages(self):
        print("You can share messages")

class WhatsappV2(WatsappV1):
    def emojis(self):
        print("You can add emojis")

class WatsappV3(WatsappV1):
    def voicenote(self):
        print("You can send your voice message")
    
vamshi=WatsappV1()
print("V1-vamshi")
vamshi.messages()

adarsh=WhatsappV2()
print("V2-adarsh")
adarsh.messages()
adarsh.emojis()

nithish=WatsappV3()
print("V3 - Nithish")
nithish.messages()
nithish.voicenote()




class  WatsappV1:
    def messages(self):
        print("You can share messages")

class WhatsappV2(WatsappV1):
    def emojis(self):
        print("You can add emojis")

class WatsappV3(WatsappV1):
    def voicenote(self):
        print("You can send your voice message")

class WhatsappV4(WhatsappV2,WatsappV3):
    def stickers(self):
        print("You can send stickers")
    
nithish=WhatsappV4()
print("V3 - Nithish")
nithish.messages()
nithish.emojis()
nithish.voicenote()
nithish.stickers()




class A:
    def display(self):
        print("Parent class - A")

class B(A):
    def display(self):
        super().display()
        print("Child class -B")

b=B()
b.display()




class A:
    def display(self):
        print("Parent class - A")

class B(A):
    def display(self):
        super().display()
        print("Child class -B")

class C(B):
    def display(self):
        super().display()
        print("Grand Child Class - C")

c=C()
c.display()


class A:
    def display(self):
        print("Parent class - A")

class B:
    def display(self):
        print("Parent class -B")

class C(A,B):
    def display(self):
        A.display(self)
        B.display(self)
        print("Child Class - C")

c=C()
c.display()
'''

class Vehicle:
    def __init__(self, brand):
        self.brand = brand
    def start(self):
        print(f"{self.brand} vehicle started.")

class Car(Vehicle):
    def __init__(self, brand, model):
        super().__init__(brand)
        self.model = model
    def show_info(self):
        print(f"Brand: {self.brand}, Model: {self.model}")


car1 = Car("Toyota", "Fortuner Leader")
car1.start()
car1.show_info()







    
