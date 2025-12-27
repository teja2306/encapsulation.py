class Instagram:
    def __init__(self):
        self.username="alice123"
        self.__password=12345
    def setpassword(self,p):
        self.__password=p
    def getpassword(self):
        return self.__password
I=Instagram()
print(I.setpassword(45678))
print(I.getpassword())
    
    
    