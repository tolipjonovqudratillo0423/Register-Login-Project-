import json



class Login:

    def __init__(self,username,password):
        self.username = username
        self.password = password
        
    def __bool__(self):
        return self.check()
    def check(self):
        try:
            with open("users.json","r") as file:
                data = json.load(file)
        except:
            data = []
        for i in data:
            if i["username"] == self.username and i["password"] == self.password:
                return True
            
        return False
            
                


                
            



         