import functions

import time

now = time.strftime("%b %d, %Y %H:%M:%S")

print(f"It is {now}")

while True:
    user_action = input("Type add, show, edit, complete or exit: ")
    user_action = user_action.strip()
    
    if user_action.startswith("add"):
        todo = user_action[4:]

        todos = functions.get_todos()
    
        todos.append(todo)

        functions.write_todos(todos)

    elif user_action.startswith("show"):
        todos = functions.get_todos()

        for index, item in enumerate(todos):
            item = item.strip("\n")
            row = f"{index+1}. {item}"
            print(row)

    elif user_action.startswith("edit"):
        try:
            number = int(user_action[5:])
            number = number - 1

            todos = functions.get_todos()

            new_todo = input("Enter new todo: ")
            todos[number] = new_todo + "\n"

            functions.write_todos(todos)

        except ValueError:
            print("Command is not valid")
            continue

    elif user_action.startswith("complete"):
        number = int(user_action[9:])

        todos = function.get_todos()
        completed_task = todos.pop(number - 1).strip("\n")

        functions.write_todos(todos)
        
        print(f"Todo {completed_task} was removed from the list")

    elif user_action.startswith("exit"):
        break

    else:
        print("Command is not valid")