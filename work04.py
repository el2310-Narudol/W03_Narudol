# Insert list
todo_list = []

todo_list.append("home work")
todo_list.append("work out")
todo_list.append("Gaming")

print(todo_list)
more_tasks = ["cleaning", "Washing"]
todo_list.extend(more_tasks)
todo_list.insert(1, "Morning")
todo_list.insert(4, "Sleeping")
print(todo_list)
