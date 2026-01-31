from pathlib import Path
import json
from typing import List,Dict

DATA_FILE=Path("./data/dummpy.json")


def load_products() -> List[Dict]:
    if not DATA_FILE.exists():
        return []
    with open(DATA_FILE,"r",encoding="utf-8") as f:
        return json.load(f)
    


def load_all_products():
    return load_products()




def save_product(products: List[Dict]) -> None:
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(products, f, indent=2, ensure_ascii=False)
        
        
def add_product(product:dict) -> dict:
    products=load_all_products()
    for p in products:
        if p["sku"]==product["sku"]:
            raise ValueError ("product sku already extis")
    products.append(product)
    save_product(products)
    return product


# def delete_product(id:str):
#     product=load_all_products()
#     for idx,p in enumerate(product):
#         if p["id"]== str(id):
#            deleted=product.pop(idx)
#     save_product(product)
    
#     return deleted


def delete_product(id: str) -> str:
    products = load_all_products()
    for idx, p in enumerate(products):
        if p["id"] == str(id):
            deleted = products.pop(idx)
            save_product(products)
            return {"message": "Product deleted successfully", "data": deleted}
        else:
            return "product does not exits"
            




def chnage_product_details(id:str, update_data: dict) -> dict:
    products=load_all_products()
    
    for idx,product in enumerate(products):
        if product["id"]==str(id):
            for key , value in update_data.items():
                if value is None:
                    continue
                if isinstance(value, dict) and isinstance(product.get(key), dict):
                    product[key].update(value)
                else:
                    product[key] = value
        products[idx]=product
        save_product(products)
        return product
        
    
    