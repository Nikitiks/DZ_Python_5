# 1) Створіть застосунок, який дозволяє вести облік витрат. Даний застосунок має реалізовувати патерн MVC.
#    Функціонал:

# - Можливість додати нову витрату
# - Видалення існуючої витрати за id
# - Запит списку витрат
# - Виведення загальної суми витрат



# class Expense:
#     id:int
#     description:str
#     amount:float
#     def __init__(self, description, amount):
#         if(amount <= 0):
#             raise ValueError("Amount cannot be less than zero.")

#         self.description = description
#         self.amount = amount

#     def __str__(self):
#         return f"""
# id: {self.id}
# {self.description}

# {self.amount} $
# """;

# class ExpenseModel:
#     expenses = {}
#     id:int = 1

#     def add(self, expense: Expense):
#         expense.id = self.id
#         self.id += 1
#         self.expenses[expense.id] = expense

#     def getById(self, id:int) -> Expense :
#         if(len(self.expenses) == 0):
#             return None

#         return self.expenses[id]
    
#     def getAll(self) -> list:
#         return list(self.expenses.values())
    
#     def getTotalAmount(self) -> float:
#         if(len(self.expenses) == 0):
#             return 0
        
#         return sum(x.amount for x in self.expenses.values())
    
#     def delete(self, id:int) -> bool:
        
#         for expense_id in self.expenses.keys():
#             if(expense_id == id):
#                 self.expenses.pop(id)
#                 return True
            
#         return False
    
#     def update(self, expense: Expense) -> Expense:
        
#         if(expense.id in self.expenses.keys()):
#             self.expenses[expense.id] = expense
#             return expense
        
#         return None
        
# class ExpenseView:

#     def showMenu(self):
#         print("1 - Get all expenses")
#         print("2 - Get by id expense")
#         print("3 - Create expense")
#         print("4 - Update expense")
#         print("5 - Delete expense")
#         print("6 - Get total amount")
#         print("7 - Exit")
#         return(int(input("Enter your choice: ")))

#     def getTotalAmountView(self, totalAmount:float):
#         print('-'*10)
#         print(f"Total amount = {totalAmount}")
#         print('-'*10)

#     def showView(self, expense: Expense):
#         print('-'*10)
#         print(expense)
#         print('-'*10)

#     def getByIdView(self) -> int:
#         return int(input("Enter id: "))
    
#     def getAllView(self, expenses:list):
#         if(len(expenses) == 0):
#             print("Expenses empty")
#             return
#         for expense in expenses:
#             self.showView(expense)

#     def createView(self) -> Expense:
#         description = input("Ender description: ")
#         amount = float(input("Enter amount: "))

#         try:
#             expense = Expense(description, amount)
#             return expense
#         except Exception as err :
#             print(err)
#             return None
        
#     def updateView(self, expenses:list)-> Expense:
#         self.getAllView(expenses)

#         id = int(input("Enter the expense id you want update: "))
#         description = input("Ender description: ")
#         amount = float(input("Enter amount: "))
#         try:
#             expence = Expense(description, amount)
#             expence.id = id

#             return expence
#         except Exception as err:
#             print(err)
#             return None
        
    
#     def deleteView(self, expenses:list)-> int:
#         self.getAllView(expenses)

#         return int(input("Enter the expense id you want delete: "))
        
# class ExpenseController:

#     def __init__(self, model:ExpenseModel, view:ExpenseView):
#         self.expenseModel = model
#         self.expenseView = view

#     def getTotalAmountAction(self):
#         totalAmount = self.expenseModel.getTotalAmount()
#         self.expenseView.getTotalAmountView(totalAmount)

#     def getAllAction(self):
#         self.expenseView.getAllView(self.expenseModel.getAll())

#     def getByIdAction(self):
#         id = self.expenseView.getByIdView()
#         expense = self.expenseModel.getById(id)
#         self.expenseView.showView(expense)

#     def createAction(self):
#         expense = self.expenseView.createView()
#         if(expense is not None):
#             self.expenseModel.add(expense)
        
#     def updateAction(self):
#         expense = self.expenseView.updateView(self.expenseModel.getAll())
#         if(expense is not None):
#             expense = self.expenseModel.update(expense)
#             self.expenseView.showView(expense)

#     def deleteAction(self):
#         id = self.expenseView.deleteView(self.expenseModel.getAll())
#         isDeleted = self.expenseModel.delete(id)

#         if(isDeleted):
#             print("Correct deleting expense")
#         else:
#             print("Error deleting expense")

# model = ExpenseModel()
# view = ExpenseView()
# controller = ExpenseController(model, view)

# while(True):
#     choice = controller.expenseView.showMenu()

#     match choice:
#         case 1:
#             controller.getAllAction()
#         case 2:
#             controller.getByIdAction()
#         case 3:
#             controller.createAction()
#         case 4:
#             controller.updateAction()
#         case 5:
#             controller.deleteAction()
#         case 6:
#             controller.getTotalAmountAction()
#         case 7:
#             print("Exit!")
#             break
#         case _:
#             print("Wrong choice on the menu")
    
# 2) Створіть застосунок "Книга рецептів", який дозволяє виконувати наступні операції:

# - Додавання рецепта: Користувач може додати новий рецепт у книгу, вказавши назву, опис, список інгредієнтів та інструкцію з приготування.
# - Видалення рецепта: Користувач може видалити рецепт за його ідентифікатором.
# - Редагування рецепта: Користувач може редагувати рецепт, змінюючи назву, опис, інгредієнти та інструкцію.
# - Збереження рецептів: Рецепти зберігаються у JSON-файлі, щоб інформація зберігалася між запусками застосунку.

# Шаблони:

# 1. Список усіх страв
# 2. Шаблон, що відображає весь рецепт

# Під час запуску застосунку необхідно завантажувати всі рецепти
# ВИКОРИСТОВУВАТИ MVT

import json
from abc import abstractmethod, ABC

# class Recipe:
#     id:int
#     title:str
#     description:str
#     ingredients:str
#     instruction:str

#     def __init__(self, title:str, description:str, ingredients:str, instruction:str):
#         self.id = 0
#         self.title = title
#         self.description = description
#         self.ingredients = ingredients
#         self.instruction = instruction
    
#     def __str__(self):
#         return f"""
# {'-'*20}
# id: {self.id}
# {self.title}
# --------------
# {self.description}
# --------------
# ingredients: {self.ingredients}

# instruction: {self.instruction}
# {'-'*20}

# """
    

# class RecipeBookModel:
   
#     def __init__(self, file:str = "recipes.json"):
#         self.recipes = {}
#         self.file = file
#         self.id = 1
#         self.loadingFromFile()
        
        

#     def getById(self,id:int):
#         if(id in self.recipes):
#             return self.recipes[id]
#         return None

#     def getAll(self):
#         return self.recipes.values()

#     def add(self, recipe:Recipe):
#         recipe.id = self.id
#         self.id +=1
#         self.recipes[recipe.id] = recipe

#     def delete(self, id:int):
#         if(id in self.recipes):
#             del self.recipes[id]
    
#     def update(self, recipe:Recipe):
#         if( recipe.id in self.recipes):
#             self.recipes[recipe.id] = recipe
#             print("recipe update")
#             return
#         print("Error update")
    
#     def saveToFile(self, file:str = "recipes.json"):
#         if(len(self.recipes) == 0):
#             return
        
#         data = []

#         for recipe in self.recipes.values():
#             js = {
#                 "id": recipe.id,
#                 "title": recipe.title,
#                 "description": recipe.description,
#                 "ingredients": recipe.ingredients,
#                 "instruction": recipe.instruction
#             }
#             data.append(js)

#         self.file = file
#         try:
#             with open(file, "w", encoding="utf-8") as f:
#                 json.dump(data, f)
#             print("Correct saving to file")
#         except Exception as err:
#             print(f"Error saving into file: {err}")

#     def loadingFromFile(self):
#         try:
#             data = []
#             with open(self.file,"r",encoding="utf-8") as f:
#                 data = json.load(f)
#             for item in data:
#                 recipe = Recipe(
#                     item["title"],
#                     item["description"],
#                     item["ingredients"],
#                     item["instruction"]
#                 )
#                 recipe.id = item["id"]
#                 self.recipes[recipe.id] = recipe
#                 self.id = recipe.id + 1
#         except Exception as err:
#             print(err)

# class RecipeTemplate(ABC):
#     @abstractmethod
#     def render(self, recipes:list):
#         pass

# class RecipeBookView:
#     def __init__(self, model:RecipeBookModel):
#         self.model = model

#     def render(self, template:RecipeTemplate):
#         template.render(self.model.getAll())
    
# class RecipeList(RecipeTemplate):
#     def render(sefl, recipes:list):
#         if len(recipes) == 0:
#             print("Recipe book empty")
#         else:
#             for recipe in recipes:
#                 print('-'*10)
#                 print(recipe.id)
#                 print(recipe.title)
#                 print('-'*10)

# class RecipeFull(RecipeTemplate):
#     def render(sefl, recipes:list):
#         if len(recipes) == 0:
#             print("Recipe book empty")
#         else:
#             for recipe in recipes:
#                 print(recipe)

# def showMenu()-> int:
#     print("1 - Get all recipes list")
#     print("2 - Get all recipes full")
#     print("3 - Get by id recipe")
#     print("4 - Add recipe")
#     print("5 - Update recipe")
#     print("6 - Delete recipe")
#     print("7 - Exit")
#     return int(input("Enter your choice: "))

# def createRecipe()-> Recipe:
#     title = input("Recipe title: ")
#     desc = input("Description: ")
#     ingr = input("Ingredients: ")
#     instr = input("Instruction: ")
#     return Recipe(title, desc, ingr, instr)

# def getByIdRecipe() -> int:
#     return int(input("Enter id recipe: "))

# def updateRecipe() -> Recipe:
#     id = int(input("Recipe id: "))
#     title = input("Recipe title: ")
#     desc = input("Description: ")
#     ingr = input("Ingredients: ")
#     instr = input("Instruction: ")
#     recipe = Recipe(title, desc, ingr, instr)
#     recipe.id = id
#     return recipe

    
# model = RecipeBookModel()
# view = RecipeBookView(model)
# list_tmpl = RecipeList()
# full_tmpl = RecipeFull()

# while True:
#     choice = showMenu()

#     match choice:
#         case 1:
#             view.render(list_tmpl)
#         case 2:
#             view.render(full_tmpl)
#         case 3:
#             view.render(list_tmpl)
#             view.model.getById(getByIdRecipe())
#         case 4:
#             view.model.add(createRecipe())
#         case 5: 
#             view.render(list_tmpl)
#             view.model.update(updateRecipe())
#         case 6:
#             view.render(list_tmpl)
#             view.model.delete(getByIdRecipe())
#         case 7:
#             view.model.saveToFile()
#             print("Exit!")
#             break
#         case _:
#             print("Wrong choice")


    
# 3) Створіть клас «Фільм», який має зберігати таку інформацію:

# - назва фільму;
# - жанр;
# - режисер;
# - рік випуску;
# - тривалість;
# - студія;
# - актори:
#   = П.І.Б.
#   = роль.

# Реалізуйте MVT-патерн для класу «Фільм»
# Створіть декілька представлень для фільму:

# - Повна інформація про фільм
# - Коротка інформація (назва, рік випуску, жанр)
#   Створіть представлення для актора:
# - Виводить повну інформацію про актора

class Actor:
    def __init__(self, fullname:str, role:str):
        self.fullname = fullname
        self.role = role
    def __str__(self):
        return f"""
Fullname: {self.fullname}
Role: {self.role}
"""

class Film:
    def __init__(self, title:str, genre:str, director:str, year:int, duration:str, studio:str, actors:list):
        self.title = title
        self.genre = genre
        self.director = director
        self.year = year
        self.duration = duration
        self.studio = studio
        self.actors = actors
    def __str__(self):
        return f"""
{'-'*10}
{self.title}
Genre: {self.genre}
Director: {self.director}
Year: {self.year}
Duration {self.duration}
Studio: {self.studio}
Actors: {'\n'.join(f"\n{'-'*5}{actor}{'-'*5}" for actor in self.actors)}
{'-'*10}
"""
    
class FilmTemplate(ABC):
    @abstractmethod
    def render(film:Film):
        pass

class FilmBriefTemplate(FilmTemplate):
    def render(self,film:Film):
        print('-'*10)
        print(film.title)
        print(f"Genre: {film.genre}")
        print(f"Year: {film.year}")
        print('-'*10)

class FilmFullTemplate(FilmTemplate):
    def render(self,film:Film):
        print(film)

class FilmView:
    def __init__(self, model:Film):
        self.model = model

    def render(self, template:FilmTemplate):
        template.render(self.model)

class ActorTemplate(ABC):
    @abstractmethod
    def render(actors:list):
        pass

class ActorFullTemplate(ActorTemplate):
    def render(self,actors:list):
        for actor in actors:
            print('-'*10)
            print(actor)
            print('-'*10)

class ActorView:
    def __init__(self, model:list):
        self.model = model
    
    def render(self, template:ActorTemplate):
        template.render(self.model)

def show_menu() -> int:
    print("1 - Show brief film")
    print("2 - Show full film")
    print("3 - Show actors")
    print("4 - Exit")
    return int(input("Ender your choice: "))




brief_tmpl = FilmBriefTemplate()
full_tmpl = FilmFullTemplate()
actor_tmpl = ActorFullTemplate()

actors = [Actor("Leonardo DiCaprio", "Jack Dawson"), Actor("Kate Winslet", "Rose DeWitt Bukater")]
model = Film("Titanic", "Romance/Drama", "James Cameron", 1997, "3h 14m", "Paramount Pictures", actors)
film_view = FilmView(model)
actor_view = ActorView(actors)

while True:
    choice = show_menu()

    match choice:
        case 1:
            film_view.render(brief_tmpl)
        case 2:
            film_view.render(full_tmpl)
        case 3:
            actor_view.render(actor_tmpl)
        case 4:
            print("Exit!")
            break
        case _:
            print("Wrong choice")
