from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
import uuid

app = FastAPI()
templates = Jinja2Templates(directory="templates")

# Base de données simulée
PRODUCTS = {
    "1": {"name": "Casque Audio", "price": 15000},
    "2": {"name": "Souris Gaming", "price": 8000},
    "3": {"name": "Clavier Méca", "price": 25000}
}

@app.get("/", response_class=HTMLResponse)
async def read_shop(request: Request):
    return templates.TemplateResponse("index.html", {"request": request, "products": PRODUCTS})

# C'est cette fonction qui remplace l'ancienne
@app.post("/checkout")
async def create_payment(request: Request, product_id: str = Form(...)):
    product = PRODUCTS.get(product_id)
    if not product:
        return {"error": "Produit non trouvé"}
    
    transaction_id = f"TXN-{uuid.uuid4().hex[:8].upper()}"
    
    # On renvoie maintenant le fichier checkout.html avec les infos du produit
    return templates.TemplateResponse("checkout.html", {
        "request": request,
        "item": product["name"],
        "amount": product["price"],
        "transaction_id": transaction_id
    })