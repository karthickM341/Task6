#Task 1.Encapsulation.

class User:
    def __init__(self):
        
        self.__user_name = ""
        self.__pwd = ""

    def set_user(self, user_name, pwd):
        self.__user_name = user_name
        self.__pwd = pwd

    def get_user(self):
        return self.__user_name

    def register(self):
        print(f"Registering user: {self.__user_name}")

    def login(self):
        print(f"Logging in: {self.__user_name}")


# Creating object
user1 = User()

user1.set_user("john", "1234")

user1.register()
user1.login()


#Task 2.Inheritance(User-> student,faculty)
class User:
    def register(self):
        print("User Registered")

    def login(self):
        print("User Logged in")


class Student(User):
    def student_greet(self):
        print("Hello Student")

class Faculty(User):
    def faculty_greet(self):
        print("Hello Faculty")

class TempFaculty(Faculty):
    def tempFaculty_greet(self):
        print("Hello Temp Faculty")


# Creating Objects
print("---- Student ----")
s = Student()
s.register()          
s.login()             
s.student_greet()     

print("\n---- Faculty ----")
f = Faculty()
f.register()          
f.login()             
f.faculty_greet()     

print("\n---- Temp Faculty ----")
t = TempFaculty()
t.register()              
t.login()                 
t.faculty_greet()         
t.tempFaculty_greet()     


# ❌ Parent cannot access child methods
print("\n---- Parent Object ----")
u = User()
u.register()
u.login()



#Task3.Method overriding

class User:
    def greet(self):
        print("Welcome User")

class Student(User):
    def greet(self):
        print("Welcome Student")

class Faculty(User):
    def greet(self):
        print("Welcome Faculty")


# Creating objects
student = Student()
faculty = Faculty()
user = User()

student.greet()   
faculty.greet()   
user.greet()      

#Task 4.Method chaining.

class User:
    
    def register(self):
        print("registered")
        return self   
    
    def login(self):
        print("logined")
        return self   
    
    def greet(self):
        print("enjoy everyone")
        return self  


# Create object
user = User()

user.login().greet().register()

#Task 5.Combained Task.

class User:
    users_count = 0   

    def __init__(self, username, pwd):
        self.__username = username
        self.__pwd = pwd
        User.users_count += 1

    def get_user(self):
        return self.__username

    def login(self):
        print("logined")
        return self

    def greet(self):
        print("Welcome User")
        return self

    def register(self):
        print("registered")
        return self

class Student(User):
    def greet(self):   
        print("Welcome Student")
        return self

class Faculty(User):
    def greet(self):   
        print("Welcome Faculty")
        return self



# Creating Objects
user1 = Student("john", "1234")
user2 = Faculty("alex", "5678")

print("---- Student ----")
user1.login().greet().register()

print("\n---- Faculty ----")
user2.login().greet().register()

print("\nUsername:", user1.get_user())

print("\nTotal Users Created:", User.users_count)
