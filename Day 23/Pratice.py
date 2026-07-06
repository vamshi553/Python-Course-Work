class Student:
    def __init__(self,name,marks):
        self.name= name
        self.marks= marks

    def is_passed(self):
        avg = sum(self.marks)/len(self.marks)
        if avg>=40:
            return "Pass"
        return "Fail"
               
    
s= Student('vamshi',[30,21,11])
print("Passed:",s.is_passed())
