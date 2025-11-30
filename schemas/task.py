from pydantic import BaseModel, Field, computed_field, field_validator
from typing import Optional, Union
import re

class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None
    done: bool
    price: Optional[Union[int, str]] = None
    
    @field_validator('price', mode='before')
    @classmethod
    def parse_price(cls, v):
        if v is None or v == '':
            return None
        if isinstance(v, (int, float)):
            return int(v)
        if isinstance(v, str):
            # Remove tudo exceto números
            cleaned = re.sub(r'[^\d]', '', str(v).strip())
            if not cleaned:
                return None
            try:
                return int(cleaned)
            except (ValueError, TypeError):
                return 0
        return 0

class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    done: Optional[bool] = None
    price: Optional[Union[int, str]] = None
    
    @field_validator('price', mode='before')
    @classmethod
    def parse_price(cls, v):
        if v is None or v == '':
            return None
        if isinstance(v, (int, float)):
            return int(v)
        if isinstance(v, str):
            # Remove tudo exceto números
            cleaned = re.sub(r'[^\d]', '', str(v).strip())
            if not cleaned:
                return None
            try:
                return int(cleaned)
            except (ValueError, TypeError):
                return 0
        return 0

class TaskResponse(BaseModel):
    id: int
    title: str
    description: Optional[str] = None
    done: bool
    price: Optional[int] = None
    user_id: int
    
    @computed_field
    @property
    def formatted_price(self) -> Optional[str]:
        if self.price is None:
            return None
        # Divide por 100 para criar a moeda formatada
        price_in_reais = self.price / 100
        return f"R$ {price_in_reais:,.2f}".replace(',', 'X').replace('.', ',').replace('X', '.')

    class Config: 
        from_attributes = True 
