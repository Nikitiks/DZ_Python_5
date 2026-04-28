
# import json
# from abc import abstractmethod, ABC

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

