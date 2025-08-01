import random
import datetime
name_var = ""
var_id=1
class UserManager:

    logged_in=False
    user_lst=[]

    def register(self):
        dct = {}
        while True:
            user_exist = False
            username = input("enter your username --> ")
            for user in self.user_lst:
                if user["username"]==username:
                    user_exist=True
                    print("username already taken!")
                    break
                else:
                    continue
            if user_exist:
                continue
            else:
                break

        while True:
            user_exist = False
            email = input("enter your email --> ")
            for user in self.user_lst:
                if user["email"]==email:
                    user_exist=True
                    print("email already taken!")
                    break
                else:
                    continue
            if user_exist:
                continue
            else:
                break
        
        while True:
            password = input("enter your password --> ")
            conf_passw = input("enter your password one more time --> ")
            if conf_passw==password:
                break
            else:
                print("passwords are not identical")
            
        dct["username"]=username
        dct["email"]=email
        dct["password"]=password
        self.user_lst.append(dct)
        print()
        print("you registered successfully!!")

    
    def login(self):
        username = input("enter your username --> ")
        password = input("enter your password --> ")
        for user in self.user_lst:
            if user['username']==username and user["password"]==password:
                global name_var
                name_var=username
                self.logged_in=True
                print()
                print("you have logged in successfully!!")
                return
        print("username or password is incorrect!")
    
    def reset_password(self):
        email = input("enter your email --> ")
        for user in self.user_lst:
            if user["email"]==email:
                rand = random.randint(1000,10000)
                with open("email.txt","w")as file:
                    file.write(str(rand))
                num=int(input("enter the 4 digit number that vas sent to your email --> "))
                if num==rand:
                    new_pass = input("enter your new password --> ")
                    user['password']=new_pass
                    print()
                    print("your password has been reseted!")
                    return
        print("this email is not registered!")

class Tasks:
    tasks_lst = []

    def add_task(self):
        dct = {}
        while True:
            name_exist = False
            name = input("enter your task name --> ")
            for name1 in self.tasks_lst:
                if name1["name"]==name:
                    name_exist=True
                    print("task with this name already exist!")
                    break
                else:
                    continue
            if name_exist:
                continue
            else:
                break
        desc = input("enter your task description --> ")
        username = name_var
        due_date = input("enter your due date by this format (YYYY-MM-DD) --> ")
        global var_id
        idx=var_id
        dct["id"]=idx
        dct["name"]=name
        dct["desc"]=desc
        dct["username"]=username
        dct["due_date"]=due_date
        self.tasks_lst.append(dct)
        print()
        print("your task has been added successfully!!")
        var_id+=1
    
    def get_all_tasks(self):
        for tasks in self.tasks_lst:
            if tasks["username"] == name_var:
                print(f"""
                      
Task Id             --> {tasks["id"]}
Task Name           --> {tasks["name"]}
Task Description    --> {tasks["desc"]}
Task Username       --> {tasks["username"]}
Task Due date       --> {tasks["due_date"]}

{"-"*20}""")

    def get_task_by_id(self):
        n=int(input("enter your task id --> "))
        for tasks in self.tasks_lst:
            if tasks["username"] == name_var and tasks["id"]==n:
                print(f"""
                      
Task Id             --> {tasks["id"]}
Task Name           --> {tasks["name"]}
Task Description    --> {tasks["desc"]}
Task Username       --> {tasks["username"]}
Task Due date       --> {tasks["due_date"]}

{"-"*20}""")    
                
    def edit_task_by_id(self):
        n = int(input("enter your task id --> "))
        for edit in self.tasks_lst:
            if edit["id"]==n:
                edit["name"] = input("enter nev task name --> ")
                edit["desc"] = input("enter nev task description --> ")
                edit["due_date"] = input("enter nev task due date by this format (YYYY-MM-DD) --> ")
                print("task has been edited successfully!")
                return
        print(f"task vith id {n} does not exist")
        
    def delete_task_by_id(self):
        n=int(input("enter your task id --> "))
        for delete in self.tasks_lst:
            if delete['id']==n:
                self.tasks_lst.remove(delete)
                print()
                print("task has been successfully deleted!")
                return
        print(f"task vith id of {n} does not exist!")
    
    def search_tasks_by_name(self):
        searc_nam = input("enter the name of the task --> ")
        for search in self.tasks_lst:
            if search["name"]==searc_nam and search["username"]==name_var:
                print(f"""
                      
Task Id             --> {search["id"]}
Task Name           --> {search["name"]}
Task Description    --> {search["desc"]}
Task Username       --> {search["username"]}
Task Due date       --> {search["due_date"]}

{"-"*20}""")
                

    
user = UserManager()  
task = Tasks()  
while True:
    n = int(input("""
                  
1.register
2.login
3.reset password
4.exit
                  
choose your option --> """))
    if n==1:
        user.register()
    if n==2:
        user.login()
        while user.logged_in:
            b = int(input("""

1.add new task
2.get all tasks
3.get task by id
4.edit task by id
5.delete task by id
6.search
7.logout
            
choose your option --> """))
            if b==1:
                task.add_task()
            if b==2:
                task.get_all_tasks()
            if b==3:
                task.get_task_by_id()
            if b==4:
                task.edit_task_by_id()
            if b==5:
                task.delete_task_by_id()
            if b==6:
                task.search_tasks_by_name()
            if b==7:
                user.logged_in=False
            
    if n==3:
        user.reset_password()
    if n==4:
        break