todos = [
    {"id":1, "title": "Zuhaib Ali", "location":"Faisalabad", "description":"Testing 1"},
    {"id":2, "title": "Hamza Jahangeer", "location":"Lahore", "description":"Testing 2"},
    {"id":3, "title": "Abdullah Shafique", "location":"Multan", "description":"Testing 3"},
]

# Create New Todo
# newTodoTitle = input('Enter Todo Title: ')
# newTodoLocation = input('Enter Todo Location: ')
# newTodoDescription = input('Enter Todo Description: ')

# todoData = {
#     "id": len(todos) + 1,
#     "title": newTodoTitle,
#     "location": newTodoLocation,
#     "description": newTodoDescription,
# }
# todos.append(todoData)

# Update Exisiting Todo
# updatedId = int(input('Enter todo id: '))
# updatedTitle = input("Enter New Title For Update: ")

# def updateTodo(todo):
#     if(todo['id'] == updatedId):
#         return {
#             "id": todo['id'],
#             "title": updatedTitle,
#             "location": todo['location'],
#             "description": todo['description'],
#         }
#     else:
#         return todo

# todos = list(map(updateTodo, todos))
# print(todos)    


# Delete todo
# deleteId = int(input('Enter todo id: '))

# def deleteTodo(todo):
#     if(todo['id'] != deleteId):
#         return todo

# todos = list(filter(deleteTodo,todos))
# print(todos)


# Dictoniry
# userData = {
#     "name":"Zuhaib",
#     "email":"zuhaib@gmail.com",
#     "phone": 3267127657,
#     "address":"Lahore"
# }

# userData['address'] = 'Faisalabad'
# print(userData)