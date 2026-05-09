from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.security import get_current_user, get_current_admin
from app.models.user import User
from app.schemas.user import UserResponse, UserUpdate, ChangePassword
from passlib.context import CryptContext

router = APIRouter(prefix="/api/user", tags=["用户模块"])
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


@router.get("/info", response_model=UserResponse)
def get_user_info(current_user: User = Depends(get_current_user)):
    return current_user


@router.put("/info", response_model=UserResponse)
def update_user_info(
    user_update: UserUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if user_update.phone is not None:
        current_user.phone = user_update.phone
    db.commit()
    db.refresh(current_user)
    return current_user


@router.put("/password", response_model=dict)
def change_password(
    password_data: ChangePassword,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if not pwd_context.verify(password_data.old_password, current_user.password_hash):
        raise HTTPException(status_code=400, detail="原密码错误")
    
    current_user.password_hash = pwd_context.hash(password_data.new_password)
    db.commit()
    return {"message": "密码修改成功"}


@router.get("/list", response_model=dict)
def get_user_list(
    page: int = 1,
    page_size: int = 10,
    keyword: str = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin)
):
    query = db.query(User)
    if keyword:
        query = query.filter(User.username.contains(keyword))
    
    total = query.count()
    users = query.offset((page - 1) * page_size).limit(page_size).all()
    
    return {
        "total": total,
        "items": [UserResponse.model_validate(u) for u in users]
    }


@router.put("/{user_id}/status", response_model=UserResponse)
def update_user_status(
    user_id: int,
    user_update: UserUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin)
):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")
    
    if user_update.status:
        user.status = user_update.status.value
    if user_update.role:
        user.role = user_update.role.value
    
    db.commit()
    db.refresh(user)
    return user


@router.delete("/{user_id}", response_model=dict)
def delete_user(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin)
):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")
    
    if user.id == current_user.id:
        raise HTTPException(status_code=400, detail="不能删除自己")
    
    db.delete(user)
    db.commit()
    return {"message": "删除成功"}
