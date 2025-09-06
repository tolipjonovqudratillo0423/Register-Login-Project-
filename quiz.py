import string 
from random import choices


class Hangman:
    def __init__(self):
        self.word = choices(ism.words)
        self.live = 20
        self.found = ["*" for i in range (len(self.word))]
        self.eski = {i: {i:0,"count":self.word.count(i)}for i in self.word }
    def start (self):
        print(self.word)
        while True :
            print(self.show())
            self.check()
            if "".join(self.found) == self.word:
                print("You Win")
                break
            if self.live == 0:
                print("You Lose")
                break
    def check(self):
        belgi = input("Enter your letter : ").lower()
        if belgi in self.word:
            if self.eski[belgi]["count"] > 0:
                self.found[self.word.index(belgi,self.eski[belgi][belgi])] = belgi 
                self.eski[belgi][belgi] =self.word.index(belgi,self.eski[belgi][belgi]) + 1
                self.eski[belgi]["count"] -= 1
                if self.eski[belgi]["count"] == 0:
                    del self.eski[belgi]
        else:
            self.live -= 1 
    def show(self):
        return " ".join(self.found) + f"\nYou have {self.live} live left"
game = Hangman()
game.start()