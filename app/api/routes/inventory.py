from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db

from app.models.inventory import Inventory
from app.models.product import Product

from app.schemas.inventory import (
    InventoryCreate,
    InventoryUpdate,
    InventoryResponse
)

router = APIRouter(
    prefix="/inventory",
    tags=["Inventory"]
)


# CREATE INVENTORY
@router.post("/", response_model=InventoryResponse)
def create_inventory(
    payload: InventoryCreate,
    db: Session = Depends(get_db)
):

    product = (
        db.query(Product)
        .filter(Product.id == payload.product_id)
        .first()
    )

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    inventory = Inventory(
        product_id=payload.product_id,
        available_stock=payload.available_stock
    )

    db.add(inventory)
    db.commit()
    db.refresh(inventory)

    return inventory


# GET ALL INVENTORY
@router.get("/")
def get_inventory(
    db: Session = Depends(get_db)
):
    return db.query(Inventory).all()


# GET INVENTORY BY ID
@router.get("/{inventory_id}")
def get_inventory_by_id(
    inventory_id: int,
    db: Session = Depends(get_db)
):

    inventory = (
        db.query(Inventory)
        .filter(Inventory.id == inventory_id)
        .first()
    )

    if not inventory:
        raise HTTPException(
            status_code=404,
            detail="Inventory not found"
        )

    return inventory


# UPDATE INVENTORY
@router.put("/{inventory_id}")
def update_inventory(
    inventory_id: int,
    payload: InventoryUpdate,
    db: Session = Depends(get_db)
):

    inventory = (
        db.query(Inventory)
        .filter(Inventory.id == inventory_id)
        .first()
    )

    if not inventory:
        raise HTTPException(
            status_code=404,
            detail="Inventory not found"
        )

    inventory.available_stock = payload.available_stock

    db.commit()
    db.refresh(inventory)

    return inventory


# DELETE INVENTORY
@router.delete("/{inventory_id}")
def delete_inventory(
    inventory_id: int,
    db: Session = Depends(get_db)
):

    inventory = (
        db.query(Inventory)
        .filter(Inventory.id == inventory_id)
        .first()
    )

    if not inventory:
        raise HTTPException(
            status_code=404,
            detail="Inventory not found"
        )

    db.delete(inventory)
    db.commit()

    return {
        "status": True,
        "message": "Inventory deleted successfully"
    }


# CURRENT STOCK API
@router.get("/stock/{product_id}")
def current_stock(
    product_id: int,
    db: Session = Depends(get_db)
):

    inventory = (
        db.query(Inventory)
        .filter(Inventory.product_id == product_id)
        .first()
    )

    if not inventory:
        raise HTTPException(
            status_code=404,
            detail="Inventory not found"
        )

    return {
        "product_id": product_id,
        "available_stock": inventory.available_stock
    }