
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas import ValidRecordCreate

from app.database import get_db
from sqlalchemy import func
from app import models

router = APIRouter()



# GET: Retrieve one valid record by ID
@router.get("/valid-records/{record_id}")
def get_valid_record(
    record_id: int,
    db: Session = Depends(get_db)
):

    record = db.query(models.ValidRecord).filter(
        models.ValidRecord.id == record_id
    ).first()

    if record is None:
        raise HTTPException(
            status_code=404,
            detail="Record not found"
        )

    return {
        "id": record.id,
        "upload_id": record.upload_id,
        "name": record.name,
        "email": record.email,
        "phone": record.phone,
        "date": record.date
    }



# GET: Retrieve all valid records
@router.get("/valid-records")
def get_all_valid_records(db: Session = Depends(get_db)):

    records = db.query(models.ValidRecord).order_by(
        models.ValidRecord.id.desc()
    ).all()

    return {
        "total_valid_records": len(records),
        "records": [
            {
                "id": record.id,
                "upload_id": record.upload_id,
                "name": record.name,
                "email": record.email,
                "phone": record.phone,
                "date": record.date
            }
            for record in records
        ]
    }



# POST: Create a valid record manually
@router.post("/valid-records")
def create_valid_record(
    record: ValidRecordCreate,
    db: Session = Depends(get_db)
):
    upload = db.query(models.Upload).filter(
        models.Upload.id == record.upload_id
    ).first()

    if upload is None:
        raise HTTPException(
            status_code=404,
            detail="Upload ID not found"
        )

    new_record = models.ValidRecord(
        upload_id=record.upload_id,
        name=record.name,
        email=str(record.email),
        phone=record.phone,
        date=record.date
    )

    db.add(new_record)
    db.commit()
    db.refresh(new_record)

    return {
        "message": "Record created successfully",
        "record": {
            "id": new_record.id,
            "upload_id": new_record.upload_id,
            "name": new_record.name,
            "email": new_record.email,
            "phone": new_record.phone,
            "date": new_record.date
        }
    }


# PUT: Update an existing valid record
@router.put("/valid-records/{record_id}")
def update_valid_record(
    record_id: int,
    record: ValidRecordCreate,
    db: Session = Depends(get_db)
):
    existing_record = db.query(models.ValidRecord).filter(
        models.ValidRecord.id == record_id
    ).first()

    if existing_record is None:
        raise HTTPException(
            status_code=404,
            detail="Record not found"
        )

    upload = db.query(models.Upload).filter(
        models.Upload.id == record.upload_id
    ).first()

    if upload is None:
        raise HTTPException(
            status_code=404,
            detail="Upload ID not found"
        )

    existing_record.upload_id = record.upload_id
    existing_record.name = record.name
    existing_record.email = str(record.email)
    existing_record.phone = record.phone
    existing_record.date = record.date

    db.commit()
    db.refresh(existing_record)

    return {
        "message": "Record updated successfully",
        "record": {
            "id": existing_record.id,
            "upload_id": existing_record.upload_id,
            "name": existing_record.name,
            "email": existing_record.email,
            "phone": existing_record.phone,
            "date": existing_record.date
        }
    }


# DELETE: Remove a valid record
@router.delete("/valid-records/{record_id}")
def delete_valid_record(
    record_id: int,
    db: Session = Depends(get_db)
):
    record = db.query(models.ValidRecord).filter(
        models.ValidRecord.id == record_id
    ).first()

    if record is None:
        raise HTTPException(
            status_code=404,
            detail="Record not found"
        )

    db.delete(record)
    db.commit()

    return {
        "message": "Record deleted successfully",
        "deleted_record_id": record_id
    }

# GET: Retrieve all invalid records
@router.get("/invalid-records")
def get_invalid_records(db: Session = Depends(get_db)):

    records = db.query(models.InvalidRecord).all()

    return {
        "total_invalid_records": len(records),
        "records": records
    }

# GET: Retrieve invalid records by upload ID
@router.get("/invalid-records/{upload_id}")
def get_invalid_records_by_upload(
    upload_id: int,
    db: Session = Depends(get_db)
):
    upload = db.query(models.Upload).filter(
        models.Upload.id == upload_id
    ).first()

    if upload is None:
        raise HTTPException(
            status_code=404,
            detail="Upload ID not found"
        )

    records = db.query(models.InvalidRecord).filter(
        models.InvalidRecord.upload_id == upload_id
    ).all()

    return {
        "upload_id": upload_id,
        "filename": upload.filename,
        "total_invalid_records": len(records),
        "records": records
    }

# GET: Retrieve all Excel upload history
@router.get("/uploads")
def get_upload_history(db: Session = Depends(get_db)):

    uploads = db.query(models.Upload).order_by(
        models.Upload.id.desc()
    ).all()

    return {
        "total_uploads": len(uploads),
        "uploads": [
            {
                "id": upload.id,
                "filename": upload.filename,
                "total_records": upload.total_records,
                "valid_records": upload.valid_records,
                "invalid_records": upload.invalid_records,
                "uploaded_at": upload.uploaded_at
            }
            for upload in uploads
        ]
    }

# GET: Overall Excel validation summary
@router.get("/validation-summary")
def get_validation_summary(db: Session = Depends(get_db)):

    total_uploads = db.query(models.Upload).count()

    total_records = db.query(
        func.sum(models.Upload.total_records)
    ).scalar() or 0

    total_valid_records = db.query(
        func.sum(models.Upload.valid_records)
    ).scalar() or 0

    total_invalid_records = db.query(
        func.sum(models.Upload.invalid_records)
    ).scalar() or 0

    if total_records > 0:
        success_percentage = round(
            (total_valid_records / total_records) * 100, 2
        )
        failure_percentage = round(
            (total_invalid_records / total_records) * 100, 2
        )
    else:
        success_percentage = 0
        failure_percentage = 0

    return {
        "total_uploads": total_uploads,
        "total_records": total_records,
        "valid_records": total_valid_records,
        "invalid_records": total_invalid_records,
        "success_percentage": success_percentage,
        "failure_percentage": failure_percentage
    }