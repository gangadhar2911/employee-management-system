from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.product import Product
from app.schemas.stock import StockRequest

router = APIRouter(
    prefix="/stock",
    tags=["Stock Management"]
)

@router.post("/stock-in")
def stock_in(
    request: StockRequest,
    db: Session = Depends(get_db)
):
    product = db.query(Product).filter(
        Product.id == request.product_id
    ).first()

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    product.quantity += request.quantity

    db.commit()
    db.refresh(product)

    return {
        "status": True,
        "message": "Stock added successfully",
        "product_id": product.id,
        "current_stock": product.quantity
    }


@router.post("/stock-out")
def stock_out(
    request: StockRequest,
    db: Session = Depends(get_db)
):
    product = db.query(Product).filter(
        Product.id == request.product_id
    ).first()

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    if product.quantity < request.quantity:
        raise HTTPException(
            status_code=400,
            detail="Insufficient stock"
        )

    product.quantity -= request.quantity

    db.commit()
    db.refresh(product)

    return {
        "status": True,
        "message": "Stock removed successfully",
        "product_id": product.id,
        "current_stock": product.quantity
    }