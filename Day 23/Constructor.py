'''
class Redbus:
    def __init__(self,username,phoneno):
        self.username=username
        self.phoneno=phoneno
        print(f"Welcome to the redbus{self.username}")
        Redbus.banner()

    seats={}
    for i in range(1,11):
        if i%3==0:
            seats[i]='Booked'
        else:
            seats[i]='Avaliable'

    @classmethod
    def displayseats(cls):
        for i in cls.seats:
            print(f"|{i}|{cls.seats[i]}|")

    def booking(self,seatno):
        if Redbus.seats[seatno]=='Booked':
            print("Already Booked")
        else:
            Redbus.seats[seatno]=f'Booked by {self.username}'
            print(f"Hello {self.username},You have Successfully Booked the seat")

            
    @staticmethod
    def banner():
        print(f"20% discount is going on for TS/AP Routes")

vamshi=Redbus('vamshi',7995914194)
vamshi.displayseats()
vamshi.booking(1)
vamshi.booking(7)
vamshi.booking(9)
vamshi.displayseats()

nithish = Redbus('Nithish',9856234588)
nithish.displayseats()
nithish.booking(10)
nithish.displayseats()

manoj=Redbus('Manoj',1364793164)
manoj.displayseats()
manoj.booking(6)
manoj.displayseats()



class Linkedin:
    def __init__(self,name,email,password):
        self.name=name
        self._email=email
        self.__password=password
        print(f"Welcome to the Linkedin {self.name}")

vamshi=Linkedin('vamshi','vamshi@gmail.com','Vamshi@123')
adarsh=Linkedin('adarsh','adarsh@gmail.com','adarsh@6969')



class Linkedin:
    def __init__(self,name,email,password):
        self.name=name
        self._email=email
        self.__password=password

    @property
    def accessemail(self):
        return self._email
    def getpassword(self):
        return self.__password

vamshi=Linkedin('vamshi','vamshi@gmail.com','vamshi@123')
print(vamshi.name)
print(vamshi.accessemail)
print(vamshi.getpassword())

'''

class Linkedin:
    def __init__(self,name,email,password):
        self.name=name
        self._email=email
        self.__password=password

    @property
    def accessemail(self):
        return self._email
    
    @accessemail.setter
    def accessemail(self,newemail):
        self._email=newemail

        
    def getpassword(self):
        return self.__password
    
    def setpassword(self,newpassword):
        self.__password=newpassword

vamshi=Linkedin('vamshi','vamshi@gmail.com','vamshi@123')
print(vamshi.name)
vamshi.name='Adarsh'
print(vamshi.name)
print(vamshi.accessemail)
vamshi.accessemail='adarsh@gmail.com'
print(vamshi.accessemail)
print(vamshi.getpassword())
vamshi.setpassword('adarsh@123')
print(vamshi.getpassword())





























