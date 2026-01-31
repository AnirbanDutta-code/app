from fastapi import FastAPI, HTTPException, Query, Path, Depends, Request
from services.products import load_products ,load_all_products ,add_product,delete_product,chnage_product_details
from schema.schema import Product_class ,Product_class_update
import json
from uuid import uuid4,UUID
from datetime import datetime

app=FastAPI()


##root
@app.get("/")
def root():
     return {"message": "sorted_products"}


products=load_all_products()


##load all products by id ,sorting ,limt,offset
@app.get("/products")
def list_products(
    name:str=Query(
          default=None,
          min_length=1,
          max_length=50,
          description="search by product name"
     ),

     sort_by_price:bool=Query(
         default=False,
         description="sort by price"
     ),
     order:str=Query(
         default="asc",
         description="order of sorting asc or desc"
     ),
     limit:int=Query(
          default=10,
          ge=1,
          le=100,
          description="number of products to return"
          ),
     offset:int=Query(
          default=0,
          ge=0,
          description="select offset to tell where to start"
     )
          
     ):
     
     if name:
         product_generic = name.lower()
         filtered_products = [p for p in products if product_generic in p.get("name", "").lower()]


     if not filtered_products:
          raise HTTPException(status_code=404, detail=f"product not found with name {name}")


     if sort_by_price:
          Is_reverse= order == "desc"
          sorteds=sorted(filtered_products,key=lambda p:p.get('price',0),reverse=Is_reverse)
     
          filtered_products=sorteds


          filtered_products=filtered_products[offset:offset+limit]

     return {
         "total_products": len(filtered_products),
         "products": filtered_products,
     }

## search product by id 
@app.get("/products/{product_id}", response_model=dict)
def get_product_by_id(
    product_id: str = Path(
        min_length=36,
        max_length=36,
        description="UUID of the products",
        example="c47ea2457-c4a9-4bfg-9dd5-6464r0ebe343",
    )
):
    products = load_all_products()
    for product in products:
        if product["id"] == str(product_id):
            return product
    raise HTTPException(status_code=404, detail="Product not found!")

@app.post("/products")
def create_product( product_instence:Product_class):
    product_dict = product_instence.model_dump(mode="json")
    product_dict["id"] = str(uuid4())
    product_dict["created_at"] = datetime.utcnow().isoformat() + "Z"
    try:
        add_product(product_dict)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    return product_instence




@app.delete("/product/{product_id}")
def delete_product_endpoint(product_id: UUID = Path(..., description="Product UUID")):
    try:
        result = delete_product(str(product_id))
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
     
 
@app.put("/product/{product_id}")
def update_product(
    product_id: UUID = Path(..., description="Product UUID"),
    payload: Product_class_update=...):
    try:
        updated_product=chnage_product_details(str(product_id),payload.model_dump(mode="json",exclude_unset=True))
        return updated_product
    except ValueError as ve:
        return HTTPException(status_code=404 ,detail=(str(ve)))
        
    
    
    