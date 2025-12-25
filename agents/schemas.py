from pydantic import BaseModel, Field
from typing import List


# ---------- Schema ----------
class Product(BaseModel):
    productId: str = Field(description="MongoDB ObjectId of the product")
    productDetails: str = Field(description="Concise, persuasive product description")


class LuxoraResponse(BaseModel):
    greeting: str = Field(description="Greeting message introducing Luxora")
    products: List[Product] = Field(
        description="List of recommended products (0 to 3 items)"
    )