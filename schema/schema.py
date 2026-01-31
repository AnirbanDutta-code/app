from pydantic import (
    BaseModel,
    Field,
    AnyUrl,
    field_validator,
    model_validator,
    computed_field,
    EmailStr,
)
from typing import Annotated, Literal, Optional, List
from uuid import UUID
from datetime import datetime

##CREATE NEW PRODUCT

## class for the seller 
class Seller(BaseModel):
    seller_id:UUID
    name:Annotated[
        str,
        Field(min_length=2,
              max_length=20,
              description="Seller`s name ",
              examples=["Xiaomi store India ","Apple store India"]
              )
          
    ]
    
    email:EmailStr
    website:AnyUrl
    

## class for the dimensions_cm

class DimensionsCM(BaseModel):
    length: Annotated[float,
                      Field(gt=0,
                            strict=True,
                            description="Length in cm"
                            )
                      ]
    width: Annotated[float,
                     Field(gt=0,
                           strict=True,
                           description="width in cm"
                           )
                     ]
    height: Annotated[float,
                      Field(gt=0,
                            strict=True,
                            description="height in cm"
                            )
                      ]

   

## class for the final product structure
class Product_class(BaseModel):
    id:UUID
    sku: Annotated[
        str,
        Field(
            min_length=6,
            max_length=30,
            title="SKU",
            description="Stock Keeping Unit",
            examples=["XIAO-359GB-001", "APPL-212GB-049"]
        )
        ]
    name: Annotated[
        str,
        Field(
            min_length=6,
            max_length=30,
            title="Name",
            description="name of the stock",
            examples=["Xiaomi 15 Ultra"]
        )
        ]
    description: Annotated[
        str,
        Field(
            max_length=60,
            description="tell about the product ",
        )]
    category:Annotated[
        str,
        Field(
            min_length=6,
            max_length=30,
            title="Catagory",
            description="product falls under which catagory",
            examples=["mobiles", "laptops"]
        )
        ]
    brand:Annotated[
        str,
        Field(
            min_length=6,
            max_length=30,
            title="Brand",
            description="Brand name",
            examples=["Xiaomib"]
        )
        ]
    price:float
    currency:Literal["INR"]=["INR"]
    discount_percent: Annotated[
        int,
        Field(ge=0, le=90, description="Discount in percent (0-90)")
    ] = 0
    stock: Annotated[
        int,
        Field(description="Available stock (>=0)")
    ]
    is_active:Annotated[
        bool,
        Field(
            description="Is product is active"
        )
    ]
    rating:Annotated[
        float,
        Field(
            ge=0, le=5,
            strict=True,
            description="Rating out of 5"
        )
    ]
    tags: Annotated[
        Optional[List[str]],
        Field(default=None, description="upto 10 tags")
    ]
    image_urls: Annotated[
        List[AnyUrl],
        Field(description="at least one url")
    ]
    dimensions_cm: DimensionsCM
    seller: Seller
    created_at: datetime
    
    @field_validator("sku", mode="after")
    @classmethod
    def validate_sku_format(cls, value: str):
        if "-" not in value:
            raise ValueError("sku must have '-' ")
        last_word = value.split("-")[-1]
        if len(last_word) == 3 and last_word.isdigit():
            return value
        raise ValueError("SKU must end with a 3-digit sequence like -234")
    

    @model_validator(mode="after")
    @classmethod
    def validate_product_class(cls, model: "Product_class"):
            if model.stock == 0 and model.is_active:
                    raise ValueError("If stock is 0 then is_active must be False")
            if model.discount_percent > 0 and model.rating == 0:
                    raise ValueError("Discounted products must have a rating")
            return model
    

    @computed_field
    @property
    def final_price(self) -> float:
        return round(self.price * (1 - self.discount_percent / 100), 2)
    
    @computed_field
    @property
    def item_volume(self) -> float:
        all_dims=self.dimensions_cm
        return round(all_dims.length * all_dims.width * all_dims.height)
    
    
    
    
    
    
    
    ## UPDATE PRODUCT
    
    
class Sellerupdate(BaseModel):
    seller_id:UUID
    name:Optional[str]=  Field(min_length=2,max_length=20)
email:Optional[EmailStr]
website:Optional[AnyUrl]
    

## class for the dimensions_cm

class DimensionsCMupdate(BaseModel):
    length: Optional[float]=Field(gt=0)        
    width: Optional[float]=Field(gt=0)
    height: Optional[float]=Field(gt=0)

   

## class for the final product structure
class Product_class_update(BaseModel):
    name:Optional[str] = Field(min_length=3, max_length=20)

    description: Optional[str] = Field(min_length=3, max_length=60)

    category:Optional[str] = Field(min_length=3, max_length=30)

    brand:Optional[str] = Field(min_length=3, max_length=30)

    price:float

    currency:Optional[Literal["INR"]]

    discount_percent: Optional[int] = Field(gt=0, lt=90)

    stock: Optional[int] 

    is_active:Optional[bool] 

    rating:Optional[float] = Field(gt=0, lt=5)

    tags:Optional[List[str]]=Field(default=None, description="upto 10 tags")

    image_urls: Optional[List[AnyUrl]]

    dimensions_cm: Optional[DimensionsCMupdate]

    seller: Optional[Sellerupdate]

    created_at: Optional[datetime]

    
    @model_validator(mode="after")
    @classmethod
    def validate_product_class(cls, model: "Product_class"):
            if model.stock == 0 and  model.is_active:
                    raise ValueError("If stock is 0 then is_active must be False")
            if model.stock > 0 and not model.is_active:
                raise ValueError("If stock is greter then 0 then is_active must be True")
            if model.discount_percent > 0 and model.rating == 0:
                    raise ValueError("Discounted products must have a rating")
            return model
    

    @computed_field
    @property
    def final_price(self) -> float:
        return round(self.price * (1 - self.discount_percent / 100), 2)
    
    @computed_field
    @property
    def item_volume(self) -> float:
        all_dims=self.dimensions_cm
        return round(all_dims.length * all_dims.width * all_dims.height)
    
    
    
    

    
    