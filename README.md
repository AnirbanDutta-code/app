# FastAPI E-commerce API

This project is a backend API for an e-commerce platform, built using [FastAPI](https://fastapi.tiangolo.com/). It provides endpoints and data models for managing products, sellers, and related e-commerce operations.

## Features
- Product and seller data models with validation using Pydantic
- Product creation and update schemas
- Data stored in JSON files (for demo purposes)
- Example product and seller fields: SKU, name, description, category, brand, price, discount, stock, rating, tags, images, dimensions, seller info, etc.
- Validation for SKU format, stock/active logic, and discount/rating rules

## Project Structure
```
main.py                  # FastAPI app entry point
requirement.txt          # Python dependencies

schema/
  schema.py              # Pydantic models for products, sellers, etc.

services/
  products.py            # Business logic for product operations

data/
  dummpy.json            # Example data (dummy)
  products.json          # Product data
```

## Getting Started

### Prerequisites
- Python 3.10+
- pip

### Installation
1. Clone the repository:
   ```bash
   git clone <repo-url>
   cd fast_api-ecommerce/app
   ```
2. Install dependencies:
   ```bash
   pip install -r requirement.txt
   ```

### Running the API
```bash
uvicorn main:app --reload
```

The API will be available at [http://localhost:8000](http://localhost:8000).

## Data Models
- **Seller**: ID, name, email, website
- **DimensionsCM**: length, width, height
- **Product_class**: id, sku, name, description, category, brand, price, currency, discount, stock, is_active, rating, tags, image_urls, dimensions, seller, created_at, computed fields (final_price, item_volume)
- **Update Schemas**: Partial update support for products, sellers, and dimensions

## Validation Rules
- SKU must contain '-' and end with a 3-digit number
- If stock is 0, product cannot be active
- Discounted products must have a rating
- Computed fields: final price after discount, item volume
