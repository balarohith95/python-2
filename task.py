class Dog:
    def __init__(self,name,breed):
        self.name=name
        self.breed=breed
    def bark(self):
        print(f"{self.name} alias {self.breed} is barking")
dog1=Dog("Rottweiler","Rolex")
dog1.bark()
dog1=Dog("Indian pariah dog","Chimtu")
dog1.bark()
dog1=Dog("Doberman","Dogesh")
dog1.bark()