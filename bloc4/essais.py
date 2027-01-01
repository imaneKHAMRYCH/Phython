def double(x):
    return x * 2

assert double(0) == 0
assert double(4) == 8
assert double(-1) == -2
print("tout va bien")



def Mention(note):
   assert(note)>=10   
   return"valider"

text = Mention(1)  
print(text)  