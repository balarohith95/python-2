
# class user:
#     def __init__(self,name,email):
#         self.name=name
#         self.email=email
# class student(user):
#     def __init__(self, name, email,enrolledCourses):
#         super().__init__(name, email)
#         self.enrolledCourses=enrolledCourses
#     def getcourses(self):
#         print(f"{self.name} is learning {self.enrolledCourses}")
    
# class instrutcor(user):
#     def __init__(self, name, email,training):
#         super().__init__(name, email)
#         self.training=training
#     def getcourses(self):
#         print(f"{self.name} is teaching {self.training}")

# studentobj=student("rohtih","rohtih896@gmail.com",["html","css","python","js"])
# studentobj.getcourses()
# instrutcorobj=instrutcor("harish","harish@gmail.com",["frontend","backend"])
# instrutcorobj.getcourses()



class user:
    def __init__(self,name,email):
        self.name=name
        self.email=email
class student(user):
    def __init__(self, name, email,enrolledCourses):
        super().__init__(name, email)
        self.enrolledCourses=enrolledCourses
    def getcourses(self):
        print(f"{self.name} is learning {self.enrolledCourses}")
    def removecourses(self,course):
        self.enrolledCourses.remove(course)
        self.getcourses()
    def addcourses(self,course):
        self.enrolledCourses.append(course)
        self.getcourses()
    
class instrutcor(user):
    def __init__(self, name, email,training):
        super().__init__(name, email)
        self.training=training
    def getcourses(self):
        print(f"{self.name} is teaching {self.training}")

studentobj=student("rohtih","rohtih896@gmail.com",["html","css","python","js"])
# studentobj.getcourses()
# instrutcorobj=instrutcor("harish","harish@gmail.com",["frontend","backend"])
# instrutcorobj.getcourses()
studentobj.removecourses("html")
studentobj.addcourses("django")