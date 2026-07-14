from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.schemas.product import ProductCreate, ProductUpdate, ProductResponse
from app.services.product import ProductService

router = APIRouter(
    prefix="/products",
    tags=["Quản lý sản phẩm"]
)

# 1. Lấy danh sách sản phẩm
@router.get("/", response_model=List[ProductResponse])
def get_products(db: Session = Depends(get_db)):
    return ProductService.get_all(db)

# 2. Lấy chi tiết sản phẩm
@router.get("/{product_id}", response_model=ProductResponse)
def get_product(product_id: int, db: Session = Depends(get_db)):
    product = ProductService.get_by_id(db, product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Sản phẩm không tồn tại!")
    return product

# 3. Thêm sản phẩm mới
@router.post("/", response_model=ProductResponse, status_code=status.HTTP_201_CREATED)
def create_product(product_data: ProductCreate, db: Session = Depends(get_db)):
    return ProductService.create(db, product_data)

# 4. Cập nhật sản phẩm
@router.put("/{product_id}", response_model=ProductResponse)
def update_product(product_id: int, product_data: ProductUpdate, db: Session = Depends(get_db)):
    product = ProductService.update(db, product_id, product_data)
    if not product:
        raise HTTPException(status_code=404, detail="Sản phẩm không tồn tại để cập nhật!")
    return product

# 5. Xóa sản phẩm
@router.delete("/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_product(product_id: int, db: Session = Depends(get_db)):
    product = ProductService.delete(db, product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Sản phẩm không tồn tại để xóa!")
    return None