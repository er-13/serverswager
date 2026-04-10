from fastapi import FastAPI
from typing import List, Optional
from pydantic import BaseModel

# Создаем экземпляр приложения
app = FastAPI(
    title="Real Estate API",
    description="Интерактивный сервер для управления карточками недвижимости",
    version="1.0.0"
)

# Модель данных для карточки дома
class PropertyCard(BaseModel):
    id: int
    title: str
    price: str
    description: Optional[str] = "Описание скоро появится"

# Имитация базы данных
property_database = [
    {"id": 1, "title": "Вилла", "price": "500,000$"},
    {"id": 2, "title": "Дуплекс", "price": "300,000$"}
]

@app.get("/", tags=["Общие"])
def read_root():
    """Приветственное сообщение сервера"""
    return {"message": "Сервер запущен! Перейдите на /docs для просмотра Swagger UI"}

@app.get("/properties", response_model=List[PropertyCard], tags=["Недвижимость"])
def get_all_properties():
    """Возвращает список всех доступных объектов недвижимости"""
    return property_database

@app.post("/properties", tags=["Недвижимость"])
def add_new_property(new_card: PropertyCard):
    """Добавляет новую карточку в базу данных"""
    property_database.append(new_card.dict())
    return {"status": "success", "added_item": new_card}