'''
try:
    n=10
    if n%2==0:
        print("Even Number")
except NameError:
    print("name 'n' is not defined")
else:
    print("No Error Occured")
finally:
    print("End of the block")





try:
    #print(n)
    #a=int('Codegnan')
    #b=10+'20'
    l=[1,2,3,4]
    #print(l[10])
    k={1:1,2:2,3:3}
    #print(k[4])
    #a=10/0

except NameError:
    print("name 'n' is not defined")
except ValueError:
    print("Enter the valid datatype")
except TypeError:
    print("Give proper datatype")
except IndexError:
    print("Index is not found")
except KeyError:
    print("Key is not present")
except ZeroDivisionError:
    print("value is not divisible by 0")
else:
    print("No Error Occured")
finally:
    print("End of the block")



try:
    #print(n)
    #a=int('Codegnan')
    #b=10+'20'
    l=[1,2,3,4]
    print(l[10])
    k={1:1,2:2,3:3}
    #print(k[4])
    #a=10/0

except (NameError,ValueError,TypeError,IndexError,KeyError,ZeroDivisionError) as e:
    print("Error Occured:", e)
else:
    print("No Error Occured")
finally:
    print("End of the block")





try:
    #print(n)
    #a=int('Codegnan')
    #b=10+'20'
    l=[1,2,3,4]
    #print(l[10])
    k={1:1,2:2,3:3}
    print(k[4])
    #a=10/0

except Exception as e:
    print("Error Occured:", e)
else:
    print("No Error Occured")
finally:
    print("End of the block")




try:
    balance=10000
    amount=int(input())
    if amount <0:
        raise Exception("Amount needs to be > 0")
except Exception as e:
    print("Error Occured:", e)
else:
    balance-=amount
    print("Withdraw Successfull", balance)
finally:
    print("End of the block")


'''




























