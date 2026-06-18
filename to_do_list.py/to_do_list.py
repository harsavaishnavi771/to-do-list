to_do_list = []
done=[]
deleted=[]

while True:
    print("\n----TO DO LIST----")
    print("1. Add task")
    print("2. View task")
    print("3. Mark task as done")
    print("4. Delete task")
    print("5.View done tasks")
    print("6.View deleted tasks")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        to_do_list.append(input("Enter your task: "))

    elif choice == "2":
        for i, task in enumerate(to_do_list):
            print(i + 1, ".", task)

    elif choice == "3":
        num = int(input("Enter task number to mark done: "))
        if 1 <= num <= len(to_do_list):
            to_do_list[num - 1] = to_do_list[num - 1] + " ✔ DONE"
            done.append(to_do_list[num-1])
            print("Task was marked as done")
        else:
            print("Invalid task number!")

    elif choice == "4":
        num = int(input("Enter the task number you want to delete: "))

        if 1 <= num <= len(to_do_list):
            removed_task = to_do_list.pop(num - 1)
            print(removed_task, "is DELETED")
            deleted.append(removed_task)
        else:
            print("Invalid task number!")
    
    elif choice == "5":
        for i,task in enumerate(done):
            print(i+1,".",task)
    
    elif choice == "6":
        for i,task in enumerate(deleted):
            print(i+1,".",task)

    elif choice == "7":
        print("Good Bye")
        break
    