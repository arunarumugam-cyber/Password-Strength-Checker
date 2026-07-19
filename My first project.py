
password=input("enter the password:")
special="@#$%^!"

has_upper=False

has_lower=False

has_digit=False

has_special=False

for ch in password:
    if ch.isupper():
         has_upper=True
        

    if ch.islower():
        has_lower=True
       

    if ch.isdigit():
        has_digit=True


    if ch in special:
        has_special=True

score=0

if has_upper:
    score +=1
    
if has_lower:
    score +=1

if has_digit:
    score +=1

if has_special:
    score +=1

if len(password) >=8:
    score +=1
   
if has_upper:
    
    print("uppercase check:present")
else:
            print("uppercase check:missing")
            
if has_lower:
    print("lowercase check:present")
else:
    print("lowercase check:missing")

if has_digit:
    print("number check:present")
else:
      print("number check:missing")

if has_special:
    print("special character check:present")
else:
      print("special character check:missing")
                               

if len (password)>=8:
    print("length check:present")    
else:
    print("length check:missing(length less than 8) ")

    
print("password length is:",len(password))

if score== 5:
      print("password strength check:strong")
elif score==4:
     print("password strength check:medium")
else:
     print("password strength check:weak")
    
