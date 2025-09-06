from datetime import datetime
import json 
import os
import string
users = []
class Register :
    def __init__(self,fullname,year,email,username,password,confirm_password,result):
        
        self.check_fullname(fullname)
        self.fullname =fullname

        self.check_year(year)
        self.year = year 
        self.check_email(email)
        self.email = email
        self.check_username(username)
        self.username = username
        self.check_xpassword(password)
        self.password = password
        self.check_confirmpassword(confirm_password)
        self.confirm_password = confirm_password
        self.result = result
        self.write_to_json()
        
        users.append(self)
        print("Your Accaunt Created !!! #CONGRATULATOINS FOR SINGING TO US# ")
    def check_fullname(self,name):
        assert isinstance(name,str),"You need to enter your Fulname in text version !!!"
        assert len(name.split()) == 4 ,"Your fullname too short please enter your fullname like(fam ism otch og'li / qizi)"
        assert name.endswith("og'li") or name.endswith("qizi"),"Your fullname must include qizi or og'li"
    def check_year (self,year):
        
        assert isinstance(year,int),"You Year must be Number "
        assert year > 1900 and year <= datetime.now().year, "YOUR year not accaptble to our world"
        
    def check_email(self,email):
        assert email.endswith("@gmail.com") or email.endswith("@opthic.zzz") or email.endswith("@yahoo.com") or email.endswith("@yandex.ru") or email.endswith("@outlook.com"),"Your email Is WRONG !!"
    def check_username(self,uname):
        assert isinstance(uname,str)
        if not len(uname) > 8 :
            raise Exception("Your User name too short Please Write it more then 8 words")

        for i in self.load_json():
            if i["username"] == uname:
                raise NameError("THIS USERNAME ALREADY EXSIST!!!")
            
        
    def write_to_json(self): 
        if "users.json" not in os.listdir():
            with open("users.json","w") as f:
                json.dump([], f)
        with open ("users.json","r+") as f:
            try:
           
                data = json.load(f) 
            except:
                data = []
            data.append(
                    {
                        "fullname":self.fullname,
                        "year":self.year,
                        "email":self.email,
                        "username":self.username,
                        "password":self.password,
                        "result":self.result,
                    },
                )
            f.seek(0)
            json.dump(data,f,indent=4)
    def load_json(self):
        try:
            with open ("users.json","r") as f:
                data = json.load(f)
                
        except:
            data = []
        return data
    def check_xpassword(self, password):
        assert isinstance(password, str)
        assert " " not in password, "Password must not contain spaces!"
        assert any(ch.isupper() for ch in password), "Password must unclude uppercase letter"
        assert any(ch.islower() for ch in password), "Password must contain  lowercase letter"
        assert any(ch.isdigit() for ch in password), "Password must contain  digit"
        assert any(ch in string.punctuation for ch in password), "Password must contain  special character"    
    def check_confirmpassword(self,second):
        assert second == self.password,"Comfirm password Diffrent to first Password"




        