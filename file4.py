from fastapi import FastAPI,HTTPException
from pydantic import BaseModel
from typing import List

app=FastAPI( title="FAST-API сховинка" )

#першезавдання

class Shoes( BaseModel ):
    gender:str
    view_type:str
    color:str
    price:float
    manufacturer:str
    size:int

shoes_storage={
    1:Shoes
    ( 
      gender="чоловіче",
      view_type="кросовки",
      color="чорний",
      price=3000.0,
      manufacturer="nike",
      size=33 
    )
}

@app.get( "/shoes/{shoes_id}" )
def get_shoes( shoes_id:int ):
    """Отримання інформації про конкретне взуття (View/Output)"""
    if shoes_id not in shoes_storage:
        raise HTTPException( status_code=404,detail="Взуття не знайдено взагалі" )
    return shoes_storage[shoes_id]

@app.put( "/shoes/{shoes_id}/price" )
def update_shoes_price( shoes_id:int,new_price:float ):
    """Зміна ціни конкретного взуття (Бізнес логіка/Controller)"""
    if shoes_id not in shoes_storage:
        raise HTTPException( status_code=404,detail="Взуття не знайдено взагалі" )
    shoes_storage[shoes_id].price=new_price
    return { "message":"Ціну успішно оновлено для взуття","shoes":shoes_storage[shoes_id] }

@app.put( "/shoes/{shoes_id}/color" )
def update_shoes_color(shoes_id: int, new_color: str):
    """Зміна кольору взуття (Бізнес логіка/Controller)"""
    if shoes_id not in shoes_storage:
        raise HTTPException( status_code=404,detail="Взуття не знайдено взагалі" )
    shoes_storage[shoes_id].color=new_color
    return { "message":"Колір успішно оновлено для взуття","shoes":shoes_storage[shoes_id] }


#другезавдання

class Recipe( BaseModel ):
    name:str
    author:str
    category:str
    description:str
    video_link:str
    ingredients:List[str]
    cuisine:str

recipe_storage={
    1:Recipe
    (
      name="борщ", 
      author="моя бабуся", 
      category="перші страви", 
      description="чудовий борщ", 
      video_link="https://youtube.com", 
      ingredients=[ "бур`як","мясо","капуста","картопля" ], 
      cuisine="українська"
    )
}

@app.get( "/recipes/{recipe_id}" )
def get_recipe( recipe_id:int ):
    """Отримання картки всього рецепту"""
    if recipe_id not in recipe_storage:
        raise HTTPException( status_code=404,detail="Рецепт не знайдено зовсім" )
    return recipe_storage[recipe_id]

@app.put( "/recipes/{recipe_id}/author" )
def update_recipe_author( recipe_id:int,new_author:str ):
    """Зміна автора конкретного рецепту"""
    if recipe_id not in recipe_storage:
        raise HTTPException( status_code=404,detail="Рецепт не знайдено" )
    recipe_storage[recipe_id].author=new_author
    return { "message":"Автора успішно в рецепті змінено","recipe":recipe_storage[recipe_id] }

@app.post( "/recipes/{recipe_id}/ingredients" )
def add_ingredient_to_recipe( recipe_id:int,ingredient:str ):
    """Додавання інгредієнту до списку"""
    if recipe_id not in recipe_storage:
        raise HTTPException( status_code=404,detail="Рецепт не знайдено" )
    recipe_storage[recipe_id].ingredients.append(ingredient)
    return { "message":"Інгредієнт успішно додано","recipe":recipe_storage[recipe_id] }

#Длязапускумоєгопроекта

if __name__=="__main__":
    import uvicorn
    uvicorn.run( "file4:app",host="127.0.0.1",port=8000,reload=True )