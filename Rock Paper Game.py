
'''
1=rock
0 = paper
-1 = scissor
'''
import random
computer = random.choice ([1,0,-1])
ustr = input("Enter your choice(r,s,p):")
d = {"r":1,"p":0,"s":-1}
u = d[ustr]
dr ={-1:"Scissor",0:"Paper",1:"Rock"}
print(f"Computer choice: {dr[computer]}\nYour choice: {dr[u]}")

if computer == u:
    print("DRAW")
else:
    if ((computer - u) ==-2) or ((computer - u) == 1):
        print("You Win!")
    else:
        print("You Lose")
    #if computer == 1 and u == 0:
        #print("You Win!")
    #elif computer == 1 and u == -1:
        #print("You Lose")
    #elif computer == 0 and u == -1:
       # print("You Win!")
   # elif computer == 0 and u == 1:
       # print("You Win!")
    #elif computer == -1 and u == 1:
        #print("You Win!")
    #elif computer == -1 and u == 0:
       # print("You Lose")
   # else:
       # print("Something went wrong!")


