"""
API routes for Customer Retention Intelligence Platform.
"""

import traceback

import pandas as pd
from fastapi import (
    APIRouter,
    File,
    HTTPException,
    UploadFile,
)

from app.core.model_loader import loader
from app.preprocessing.inference_pipeline import (
    InferencePipeline,
)
from app.schemas.request import PredictionRequest
from app.schemas.response import PredictionResponse
from app.services.batch_prediction_service import (
    BatchPredictionService,
)
from app.services.prediction_service import (
    PredictionService,
)
from app.utils.file_validator import validate_csv

router = APIRouter(
    prefix="/api/v1",
    tags=["Prediction"],
)


# HOME
@router.get(
    "/",
    summary="API Home",
)
def home():

    return {
        "message": "Customer Retention Intelligence Platform API",
        "documentation": "/docs",
        "version": "1.0.0",
    }


# HEALTH
@router.get(
    "/health",
    summary="Health Check",
)
def health_check():

    return {
        "status": "healthy",
        "model_loaded": loader.model is not None,
        "encoder_loaded": loader.encoder is not None,
        "scaler_loaded": loader.scaler is not None,
        "version": "1.0.0",
    }


# SINGLE CUSTOMER PREDICTION
@router.post(
    "/predict",
    response_model=PredictionResponse,
    summary="Predict Customer Churn",
)
def predict_customer_churn(
    request: PredictionRequest,
):

    return PredictionService.predict(request.model_dump())


# BATCH PREDICTION
@router.post(
    "/predict/batch",
    summary="Batch Customer Prediction",
)
async def predict_batch(
    file: UploadFile = File(...),
):

    try:
        # Validate uploaded file
        validate_csv(file.filename)

        df = pd.read_csv(file.file)

        uploaded_records = len(df)

        # Enterprise preprocessing
        prepared_df, metadata_df, dropped_rows = InferencePipeline.prepare(df)

        if prepared_df.empty:
            raise ValueError("No valid customer records remained after preprocessing.")

        # Prediction
        results = BatchPredictionService.predict(
            prepared_df,
            metadata_df,
        )

        # API Response
        response = {
            "status": "success",
            "filename": file.filename,
            "uploaded_records": uploaded_records,
            "processed_records": len(prepared_df),
            "dropped_rows": dropped_rows,
            **results,
        }

        return response

    except Exception as e:
        traceback.print_exc()

        raise HTTPException(
            status_code=400,
            detail={
                "error_type": type(e).__name__,
                "message": str(e),
            },
        )
