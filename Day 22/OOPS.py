'''
class Instagram:
    def login(self,username,password):
        self.username=username
        print(f"{self.username},Welcome to the Instagram")




vamshi= Instagram()
vamshi.login('vamshi',1820431)
adarsh=Instagram()
adarsh.login('adarsh',120202)
'''
class Redbus:
    seats={}
    for i in range(1,11):
        if i%3==0:
            seats[i]='Booked'
        else:
            seats[i]='Available'

    @classmethod
    def displayseats(cls):
        for i in cls.seats:
            print(f"|{i}|{cls.seats[i]}|")

    def booking(self,seatno):
        if Redbus.seats[seatno]=='Booked':
            print("Already Booked")
        else:
            Redbus.seats[seatno]='Booked'
            print("Successfully Booked")


vamshi=Redbus()
vamshi.displayseats()
vamshi.booking(1)
vamshi.booking(7)
vamshi.booking(9)
vamshi.displayseats()
