import os
import ast
from datetime import datetime
from pathlib import Path
file=Path("was_sent.mesg")
os.system("del decrypte*")
os.system("powershell rm decrypted.mesg")
print("Message decryptor")
os.system("cls")
os.system("color 0a")
os.system("title Ascii")
print("Enter username : ")
usrname=str(input())
print("Enter sender's number:")
rec_no=int(input())
print(f"{usrname} enter the key ::")
key1 = int(input())
key=key1+int(rec_no%9)+int(rec_no%8)-int(rec_no%6)
os.system("cls")

decrypted_oneb=[]
decrypted_one=[]
def big_one():
    n=0
    if(1==1):
        with open(file, 'r') as f:
            content=f.read()
            list1=ast.literal_eval(content)
            list2 =[]
            for i in range (len(list1)):
                list2.append(chr(list1[n]))
                n+=1
            string=''.join(list2)
    else:
        print(usrname," : ")
        string = str(input())
    x=0
    y=0
    noow = []
    for i in range (len (string)):
        asciival=ord(str(string[x]))
        x+=1
        noow.append(asciival)
    for i in range (len(noow)):
        var=noow[y]-key
        decrypted_one=[]
        if ((var)%256<=10):
            something2=(var)%256
            decrypted_one.append(chr(int(something2)))
            decrypted_oneb.append(int(something2))
        elif (((var-21))%256>10 and (var-21) %256<= 68):
            something2=(noow[y]-(key+21))%256
            decrypted_one.append(chr(int(something2)))
            decrypted_oneb.append(int(something2))
        elif((var-24)%256>68 and (var-24)%256<= 72):
            something2=(noow[y]-(key+24))%256
            decrypted_oneb.append(int(something2))
            decrypted_one.append(chr(int(something2)))
        elif((var-27)%256>72 and (var-27)%256<= 84):
            something2=(noow[y]-(key+27))%256
            decrypted_oneb.append(int(something2))
            decrypted_one.append(chr(int(something2)))
        elif((var-29)%256>84 and (var-29)%256<=96):
            something2=(noow[y]-(key+29))%256
            decrypted_oneb.append(int(something2))
            decrypted_one.append(chr(int(something2)))
        elif((var-31)%256>96 and (var-31)%256<=104):
            something2=(noow[y]-(key+31))%256
            decrypted_oneb.append(int(something2))
            decrypted_one.append(chr(int(something2)))
        elif((var-35)%256>104 and (var-35)%256<= 112): 
            something2=(noow[y]-(key+35))%256
            decrypted_one.append(chr(int(something2)))
            decrypted_oneb.append(int(something2))
        elif((var-40)%256>112 and (var-40) %256<= 118):
            something2=(noow[y]-(key+40))%256
            decrypted_oneb.append(int(something2))
            decrypted_one.append(chr(int(something2)))
        elif((var-44)%256>118 and (var-44)%256<= 122):
            something2=(noow[y]-(key+44))%256
            decrypted_oneb.append(int(something2))
            decrypted_one.append(chr(int(something2)))
        elif((var-48)%256>122 and (var-48)%256<= 130):
            something2=(noow[y]-(key+48))%256
            decrypted_oneb.append(int(something2))
            decrypted_one.append(chr(int(something2)))
        elif((var-60)%256>130 and (var-60)%256<= 138):
            something2=(noow[y]-(key+60))%256
            decrypted_oneb.append(int(something2))
            decrypted_one.append(chr(int(something2)))
        elif((var-67)%256>138 and (var-67)%256<= 170):
            something2=(noow[y]-(key+67))%256
            decrypted_oneb.append(int(something2))
            decrypted_one.append(chr(int(something2)))
        elif((var-71)%256>170 and (var-71) %256<= 199):
            something2=(noow[y]-(key+71))%256
            decrypted_oneb.append(int(something2))
            decrypted_one.append(chr(int(something2)))
        elif((var-77)%256>199 and (var-77) %256<= 210):
            something2=(noow[y]-(key+77))%256
            decrypted_oneb.append(int(something2))
            decrypted_one.append(chr(int(something2)))
        elif((var-80)%256>210 and (var-80) %256<= 240):
            something2=(noow[y]-(key+11000))%256
            decrypted_oneb.append(int(something2))
            decrypted_one.append(chr(int(something2)))
        elif((var-80)%256>240 and (var-80) %256<= 251):
            something2=(noow[y]-(key+12000))%256
            decrypted_oneb.append(int(something2))
            decrypted_one.append(chr(int(something2)))
        elif((var-86)%256>251 and (var-86) %256<= 256):
            something2=(noow[y]-(key+86))%256
            decrypted_oneb.append(int(something2))
            decrypted_one.append(chr(int(something2)))
        else:
            chicken=1
        y+=1
    os.system(f"echo {decrypted_oneb} >> decrypted.mesg")
    with open("decrypted.mesg", "r") as filee:
        
        okk=filee.read().strip()
        okk=okk.strip()
        decry=ast.literal_eval(str(okk))
        p=0
    if len(decry)>=1:
        for i in range(len(decry)):
            to_append=chr(int(decry[p]))
            decrypted_one.append(to_append)
            p+=1
        decryy=''.join(decrypted_one[1:])
        print("message ::", decryy)
    else:
        chicken=2
        messeg=''.join(decrypted_one)
        print(messeg)
big_one()
os.system("powershell rm decrypted.mesg")
