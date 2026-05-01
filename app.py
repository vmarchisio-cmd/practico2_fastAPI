from fastapi import FastAPI, Body, Path, Query, HTTPException

app = FastAPI()

#(productos de dietética)
products = [
    {"id": 1, "name": "Granola", "price": 2200, "stock": 10},
    {"id": 2, "name": "Almohaditas de frutilla", "price": 1500, "stock": 25},
    {"id": 3, "name": "Avena", "price": 900, "stock": 30},
]


@app.get("/products")
def get_products(max_price: float = Query(None, gt=0, description="Precio máximo mayor a 0")):
    if max_price:
        return [p for p in products if p["price"] <= max_price]
    return products


@app.get("/products/{product_id}")
def get_product(product_id: int = Path(..., gt=0, description="ID debe ser mayor a 0")):
    for product in products:
        if product["id"] == product_id:
            return product
    raise HTTPException(status_code=404, detail="Producto no encontrado")


@app.post("/products")
def create_product(
    product: dict = Body(..., example={
        "id": 4,
        "name": "Nueces",
        "price": 3000,
        "stock": 15
    })
):
    
    for p in products:
        if p["id"] == product["id"]:
            raise HTTPException(status_code=400, detail="El ID ya existe")

    if product["price"] <= 0 or product["stock"] < 0:
        raise HTTPException(status_code=400, detail="Precio o stock inválido")

    products.append(product)
    return {"message": "Producto agregado", "product": product}


@app.put("/products/{product_id}")
def update_product(
    product_id: int = Path(..., gt=0),
    updated_product: dict = Body(...)
):
    for index, product in enumerate(products):
        if product["id"] == product_id:
            if updated_product["price"] <= 0 or updated_product["stock"] < 0:
                raise HTTPException(status_code=400, detail="Precio o stock inválido")

            products[index] = updated_product
            return {"message": "Producto actualizado", "product": updated_product}

    raise HTTPException(status_code=404, detail="Producto no encontrado")


@app.delete("/products/{product_id}")
def delete_product(product_id: int = Path(..., gt=0)):
    for index, product in enumerate(products):
        if product["id"] == product_id:
            deleted = products.pop(index)
            return {"message": "Producto eliminado", "product": deleted}

    raise HTTPException(status_code=404, detail="Producto no encontrado")