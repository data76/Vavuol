import random
import time
list = "a,e,o,u"
dataname = input("pleas input your name:")
rand = random.choice(dataname)
print(rand)
time.sleep(1)
if rand in list:
    print(f" 🟢 Your randomword ({rand}) is vavoul")
else:
   print(f" 🔴 Your randomword ({rand}) is not vavoul")
