'''
file=open('Sample.txt','r')
print(file.readlines())
file.close()




file=open('Sample.txt','r')
print(file.read())
file.seek(0)
print(file.readlines())
file.seek(0)
print(file.readline())
file.close()




with open('Sample.txt','r') as file:
    print(file.read())
    file.seek(0)
    print(file.readlines())
    file.seek(0)
    print(file.readline())
    file.close()



with open('Sample.txt','w') as file:
    file.write("File Operations")
    


with open('Samples.txt','w') as file:
    file.write("File Operations")


with open('Samples.txt','w') as file:
    file.write("Open . Close . Write . Read")



with open('Samples.txt','a+') as file:
    file.write("Open . Close . Write . Read")
    file.seek(0)
    print(file.read())
'''
with open('Samples.txt','a+') as file:
    file.write("Open . Close . Write . Read")
    file.seek(0)
    print(file.read())


































    
