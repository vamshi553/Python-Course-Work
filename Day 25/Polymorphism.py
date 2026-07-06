'''
class Hotstar:
    def __init__(self,name,phoneno):
        self.name=name
        self.phoneno=name
        print(f"Welcome to the Jio Hotstar, {self.name}")
    def dashboard(self):
        print(f"----------Dashboard Displayed----------")
    def search(self):
        print(f"You can search for the content")
    def history(self):
        print(f"You can checkout the history")
    def quality(self):
        print(f"Video Quality: 720")
    def audio(self):
        print("stereo - Audio Quality")
    def ads(self):
        print("Ads will run")
    def access(self):
        print(f"You have limited Access")
    def login(self):
        print("You can login to the single device")
class PremiumHotstar(Hotstar):
    def __init__(self,name,phoneno):
        self.name=name
        self.phoneno=name
        print(f"Welcome to the Jio Hotstar, {self.name}")
    def quality(self):
        print(f"Video Quality: 4K")
    def audio(self):
        print("Dolby - Audio Quality")
    def ads(self):
        print("Ads will not run")
    def access(self):
        print(f"You have unlimited Access")
    def login(self):
        print("You can login upto 2-3 device")

adarsh=Hotstar('adarsh',7995914194)
adarsh.dashboard()
adarsh.search()
adarsh.history()
adarsh.quality()
adarsh.audio()
adarsh.ads()
adarsh.access()
adarsh.login()

vamshi=PremiumHotstar('vamshi',7995914194)
vamshi.dashboard()
vamshi.search()
vamshi.history()
vamshi.quality()
vamshi.audio()
vamshi.ads()
vamshi.access()
vamshi.login()






class Number:
    def __init__(self,n):
        self.n=n
    def __add__(self,other):
        return self.n+other.n
    def __sub__(self,other):
        return self.n-other.n
    def __mul__(self,other):
        return self.n*other.n
    def __truediv__(self,other):
        return self.n/other.n
    def __gt__(self,other):
        return self.n>other.n
    def __lt__(self,other):
        return self.n<other.n
    def __eq__(self,other):
        return self.n==other.n
    def __str__(self):
        return str(self.n)

a=Number(12)
b=Number(20)

print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a>b)
print(a<b)
print(a==b)
print(a,b)
'''









































