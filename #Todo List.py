#Todo List
taskes=[]
def show_taskes():
    if len(taskes)==0:
        print("not be taskes")
    else:
        for i,task in enumerate(taskes):
            print(f"{i+1}.{task}")
def add_taskes():
    task=input("write name task:").strip()
    taskes.append(task)
    print("added taskes")
def delete_taskes():
    show_taskes() 
    try:
       num=int(input("enter a task you want delet:"))               
       if 1 <=num<=len(taskes):
           removed=taskes.pop(num-1)
           print(f"task is deleted{removed}")
       else:
            print("the number is not true") 
    except:
        print("please only number")

while True:
    print(" show_task 1")
    print("add_task 2")
    print("delete_task 3")
    print("out 4")
    choice=input("choice the operation:")
    if choice=="1":
        show_taskes()
    elif choice=="2":
        add_taskes() 
    elif choice=="3":
        delete_taskes()
    elif choice=="4":
        print("the task is exite")
        break
    else:
        print("the choice is not true try again")