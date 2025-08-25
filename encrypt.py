import os
os.system("del *.mesg")
os.system("powershell rm *.mesg")
os.system("@echo off")
print("Ascii returner")
os.system("cls")
os.system("color 0a")
os.system("title Ascii")
print("Enter username : ")
usrname=str(input())
os.system("cls")
print(f"Enter mobile number below {usrname} ::")
no=int(input())
os.system("")

print("Message ::")
string = str(input())

os.system("cls")
x=0
y=0
okthen = []
for i in range (len (string)):
    asciival=ord(str(string[x]))
    x+=1
    okthen.append(asciival)
encrypted_one=[] 
encrypted_oneb=[]
print("Input your key :")
key1 = int(input())
key=int(key1)+int(no%9)+int(no%8)-int(no%6)
for i in range (len(okthen)):
    if (okthen[y]<=10):
        something1=(okthen[y]+key)%256
        something3=something1
        encrypted_one.append(something1)
        encrypted_oneb.append(chr(int(something3)))
    elif (okthen[y]>10 and okthen[y] <= 68):
        something2=(okthen[y]+(21+key))%256
        something3=something2
        encrypted_one.append(something2)
        encrypted_oneb.append(chr(int(something3)))
    elif(okthen[y]>68 and okthen[y] <= 72):
        something2=(okthen[y]+(24+key))%256
        something3=something2
        encrypted_one.append(something2)
        encrypted_oneb.append(chr(int(something3)))
    elif(okthen[y]>72 and okthen[y] <= 84):
        something2=(okthen[y]+(key+27))%256
        something3=something2
        encrypted_one.append(something2)
        encrypted_oneb.append(chr(int(something3)))
    elif(okthen[y]>84 and okthen[y] <= 96):
        something2=(okthen[y]+(key+29))%256
        something3=something2
        encrypted_one.append(something2)
        encrypted_oneb.append(chr(int(something3)))
    elif(okthen[y]>96 and okthen[y] <= 104):
        something2=(okthen[y]+(key+31))%256
        something3=something2
        encrypted_one.append(something2)
        encrypted_oneb.append(chr(int(something3)))
    elif(okthen[y]>104 and okthen[y] <= 112):
        something2=(okthen[y]+(key+35))%256
        something3=something2
        encrypted_one.append(something2)
        encrypted_oneb.append(chr(int(something3)))
    elif(okthen[y]>112 and okthen[y] <= 118):
        something2=(okthen[y]+(key+40))%256
        something3=something2
        encrypted_one.append(something2)
        encrypted_oneb.append(chr(int(something3)))
    elif(okthen[y]>118 and okthen[y] <= 122):
        something2=(okthen[y]+(key+44))%256
        something3=something2
        encrypted_one.append(something2)
        encrypted_oneb.append(chr(int(something3)))
    elif(okthen[y]>122 and okthen[y] <= 130):
        something2=(okthen[y]+(key+48))%256
        something3=something2
        encrypted_one.append(something2)
        encrypted_oneb.append(chr(int(something3)))
    elif(okthen[y]>130 and okthen[y] <= 138):
        something2=(okthen[y]+(key+60))%256
        something3=something2
        encrypted_one.append(something2)
        encrypted_oneb.append(chr(int(something3)))
    elif(okthen[y]>138 and okthen[y] <= 170):
        something2=(okthen[y]+(key+67))%256
        something3=something2
        encrypted_one.append(something2)
        encrypted_oneb.append(chr(int(something3)))
    elif(okthen[y]>170 and okthen[y] <= 199):
        something2=(okthen[y]+(key+71))%256
        something3=something2
        encrypted_one.append(something2)
        encrypted_oneb.append(chr(int(something3)))
    elif(okthen[y]>199 and okthen[y] <= 210):
        something2=(okthen[y]+(key+77))%256
        something3=something2
        encrypted_one.append(something2)
        encrypted_oneb.append(chr(int(something3)))
    elif(okthen[y]>210 and okthen[y] <= 240):
        something2=(okthen[y]+(key+80))%256
        something3=something2
        encrypted_one.append(something2)
        encrypted_oneb.append(chr(int(something3)))
    elif(okthen[y]>240 and okthen[y] <= 251):
        something2=(okthen[y]+(key+84))%256
        something3=something2
        encrypted_one.append(something2)
        encrypted_oneb.append(chr(int(something3)))
    elif(okthen[y]>251 and okthen[y] <= 255):
        something2=(okthen[y]+(key+86))%256
        something3=something2
        encrypted_one.append(something2)
        encrypted_oneb.append(chr(int(something3)))
    else:
        chicken=1
    y+=1
print("Encrypted data ::") 
os.system(f"del was_sent.mesg")
os.system(f"echo {encrypted_one} >> was_sent.mesg")
message_en=''.join(encrypted_oneb)
os.system("cls")
print(message_en)
key_what=key