from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import or_
from app.core.database import get_db
from app.core.security import get_current_user, get_current_admin
from app.models.user import User
from app.models.disease import Disease
from app.schemas.disease import DiseaseCreate, DiseaseUpdate, DiseaseResponse, DiseaseListResponse

router = APIRouter(prefix="/api/diseases", tags=["病害知识库模块"])


@router.get("", response_model=DiseaseListResponse)
def get_diseases(
    page: int = 1,
    page_size: int = 10,
    crop_name: str = None,
    keyword: str = None,
    db: Session = Depends(get_db)
):
    query = db.query(Disease)
    
    if crop_name:
        query = query.filter(Disease.crop_name == crop_name)
    
    if keyword:
        query = query.filter(
            or_(
                Disease.disease_name.contains(keyword),
                Disease.symptom.contains(keyword),
                Disease.crop_name.contains(keyword)
            )
        )
    
    total = query.count()
    diseases = query.offset((page - 1) * page_size).limit(page_size).all()
    
    return DiseaseListResponse(
        total=total,
        items=[DiseaseResponse.model_validate(d) for d in diseases]
    )


@router.get("/all/crops", response_model=dict)
def get_all_crops(db: Session = Depends(get_db)):
    crops = db.query(Disease.crop_name).distinct().all()
    return {"items": [c[0] for c in crops if c[0]]}


@router.get("/{disease_id}", response_model=DiseaseResponse)
def get_disease_detail(
    disease_id: int,
    db: Session = Depends(get_db)
):
    disease = db.query(Disease).filter(Disease.id == disease_id).first()
    if not disease:
        raise HTTPException(status_code=404, detail="病害不存在")
    return disease


@router.post("", response_model=DiseaseResponse)
def create_disease(
    disease_data: DiseaseCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin)
):
    disease = Disease(**disease_data.model_dump())
    db.add(disease)
    db.commit()
    db.refresh(disease)
    return disease


@router.put("/{disease_id}", response_model=DiseaseResponse)
def update_disease(
    disease_id: int,
    disease_data: DiseaseUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin)
):
    disease = db.query(Disease).filter(Disease.id == disease_id).first()
    if not disease:
        raise HTTPException(status_code=404, detail="病害不存在")
    
    for key, value in disease_data.model_dump(exclude_unset=True).items():
        setattr(disease, key, value)
    
    db.commit()
    db.refresh(disease)
    return disease


@router.delete("/{disease_id}")
def delete_disease(
    disease_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin)
):
    disease = db.query(Disease).filter(Disease.id == disease_id).first()
    if not disease:
        raise HTTPException(status_code=404, detail="病害不存在")
    
    db.delete(disease)
    db.commit()
    return {"message": "删除成功"}
