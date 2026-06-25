from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db

from app.models.product import Product

from app.schemas.product import ProductCreate
from app.schemas.stock import StockInRequest

router = APIRouter(
    prefix="/products",
    tags=["Products"]
)


@router.post("/")
def create_product(
    product: ProductCreate,
    db: Session = Depends(get_db)
):

    new_product = Product(
        product_name=product.product_name,
        category_id=product.category_id,
        supplier_id=product.supplier_id,
        price=product.price,
        quantity=product.quantity
    )

    db.add(new_product)
    db.commit()
    db.refresh(new_product)

    return {
        "message": "Product Created Successfully",
        "data": new_product
    }


@router.get("/")
def get_products(
    db: Session = Depends(get_db)
):

    products = db.query(Product).all()

    return {
        "message": "Products Retrieved Successfully",
        "data": products
    }


@router.post("/stock-in")
def stock_in(
    stock: StockInRequest,
    db: Session = Depends(get_db)
):

    product = db.query(Product).filter(
        Product.id == stock.product_id
    ).first()

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product Not Found"
        )

    product.quantity += stock.quantity

    db.commit()
    db.refresh(product)

    return {
        "message": "Stock Added Successfully",
        "current_stock": product.quantity
    }


@router.post("/stock-out")
def stock_out(
    stock: StockInRequest,
    db: Session = Depends(get_db)
):

    product = db.query(Product).filter(
        Product.id == stock.product_id
    ).first()

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product Not Found"
        )

    if product.quantity < stock.quantity:
        raise HTTPException(
            status_code=400,
            detail="Insufficient Stock"
        )

    product.quantity -= stock.quantity

    db.commit()
    db.refresh(product)

    return {
        "message": "Stock Removed Successfully",
        "current_stock": product.quantity
    }