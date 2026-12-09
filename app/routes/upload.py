
# from fastapi import APIRouter, UploadFile, File, HTTPException
# import pandas as pd
# import io

# from app.services.validation import validate_excel_data

# router = APIRouter()


# @router.post("/upload-excel")
# async def upload_excel(file: UploadFile = File(...)):

#     if not file.filename.lower().endswith(".xlsx"):
#         raise HTTPException(
#             status_code=400,
#             detail="Please upload an .xlsx Excel file"
#         )

#     try:
#         contents = await file.read()

#         df = pd.read_excel(io.BytesIO(contents))

#         valid_records, invalid_records = validate_excel_data(df)

#         return {
#             "filename": file.filename,
#             "total_records": len(df),
#             "valid_records_count": len(valid_records),
#             "invalid_records_count": len(invalid_records),
#             "valid_records": valid_records,
#             "invalid_records": invalid_records
#         }

#     except ValueError as e:
#         raise HTTPException(
#             status_code=400,
#             detail=str(e)
#         )

#     except Exception as e:
#         raise HTTPException(
#             status_code=400,
#             detail=f"Error processing Excel file: {str(e)}"
#         )



from fastapi import APIRouter, UploadFile, File, HTTPException, Depends
from sqlalchemy.orm import Session
import pandas as pd
import io

from app.database import get_db
from app import models
from app.services.validation import validate_excel_data

router = APIRouter()


@router.post("/upload-excel")
async def upload_excel(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):

    if not file.filename.lower().endswith(".xlsx"):
        raise HTTPException(
            status_code=400,
            detail="Please upload an .xlsx Excel file"
        )

    try:
        contents = await file.read()

        if not contents:
            raise HTTPException(
                status_code=400,
                detail="Uploaded file is empty"
            )

        # Read Excel
        df = pd.read_excel(io.BytesIO(contents))

        # Validate Excel records
        valid_records, invalid_records = validate_excel_data(df)

        # Create upload summary
        upload = models.Upload(
            filename=file.filename,
            total_records=len(df),
            valid_records=len(valid_records),
            invalid_records=len(invalid_records)
        )

        db.add(upload)
        db.flush()

        # Store valid records
        for record in valid_records:
            valid_data = models.ValidRecord(
                upload_id=upload.id,
                name=record["name"],
                email=record["email"],
                phone=record["phone"],
                date=pd.to_datetime(record["date"]).date()
            )

            db.add(valid_data)

        # Store invalid records
        for record in invalid_records:
            invalid_data = models.InvalidRecord(
                upload_id=upload.id,
                row_number=record["row_number"],
                raw_data=record["raw_data"],
                errors=record["errors"]
            )

            db.add(invalid_data)

        # Save all database changes
        db.commit()

        return {
            "message": "Excel uploaded and saved successfully",
            "upload_id": upload.id,
            "filename": file.filename,
            "total_records": len(df),
            "valid_records_count": len(valid_records),
            "invalid_records_count": len(invalid_records)
        }

    except HTTPException:
        db.rollback()
        raise

    except ValueError as e:
        db.rollback()
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )

    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail=f"Upload failed: {str(e)}"
        )
