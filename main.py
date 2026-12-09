# main.py
"""
Main entry point for CareFlow Healthcare application.
Configures app startup events, middleware, routers and database initializations.
"""
import time
import logging
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.core.database import engine, Base
from app.core.exceptions import CareFlowException, exception_handler
from app.core.logging_config import setup_logging

setup_logging()
logger = logging.getLogger("CareFlow")

from app.models.patient import PatientModel
from app.api.patient import router as patient_router
from app.models.doctor import DoctorModel
from app.api.doctor import router as doctor_router
from app.models.appointment import AppointmentModel
from app.api.appointment import router as appointment_router
from app.models.ehr import EHRModel
from app.api.ehr import router as ehr_router
from app.models.clinical_note import ClinicalNoteModel
from app.api.clinical_note import router as clinical_note_router
from app.models.laboratory import LaboratoryModel
from app.api.laboratory import router as laboratory_router
from app.models.prescription import PrescriptionModel
from app.api.prescription import router as prescription_router
from app.models.billing import BillingModel
from app.api.billing import router as billing_router
from app.models.insurance import InsuranceModel
from app.api.insurance import router as insurance_router
from app.models.pharmacy import PharmacyModel
from app.api.pharmacy import router as pharmacy_router
from app.models.ward import WardModel
from app.api.ward import router as ward_router
from app.models.telemedicine import TelemedicineModel
from app.api.telemedicine import router as telemedicine_router
from app.models.notification import NotificationModel
from app.api.notification import router as notification_router
from app.models.audit_log import AuditLogModel
from app.api.audit_log import router as audit_log_router
from app.models.patient_portal import PatientPortalModel
from app.api.patient_portal import router as patient_portal_router
from app.models.analytics import AnalyticsModel
from app.api.analytics import router as analytics_router
from app.models.procedure import ProcedureModel
from app.api.procedure import router as procedure_router
from app.models.vitals import VitalsModel
from app.api.vitals import router as vitals_router
from app.models.allergen import AllergenModel
from app.api.allergen import router as allergen_router
from app.models.emergency import EmergencyModel
from app.api.emergency import router as emergency_router
from app.models.nutrition import NutritionModel
from app.api.nutrition import router as nutrition_router
from app.models.immunization import ImmunizationModel
from app.api.immunization import router as immunization_router
from app.models.security import SecurityModel
from app.api.security import router as security_router


logger.info("Initializing database tables...")
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.PROJECT_NAME,
    description="CareFlow Healthcare REST API Service - Modular Patient, Inventory, Telemedicine and Operational Portal.",
    version="1.0.0",
    openapi_url=f"{settings.API_V1_STR}/openapi.json",
    docs_url=None,
    redoc_url=None
)

from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse

app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/docs", include_in_schema=False)
async def custom_swagger_ui_html():
    html_content = """
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>CareFlow Healthcare System - API Portal</title>
        <link rel="stylesheet" type="text/css" href="/static/swagger-ui.css">
        <link rel="icon" type="image/png" href="/static/favicon.png" />
        <style>
          html { box-sizing: border-box; overflow-y: scroll; }
          *, *:before, *:after { box-sizing: inherit; }
          body { margin: 0; background: #f8fafc; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif; }
          .careflow-header {
            background: linear-gradient(135deg, #1e3a8a 0%, #0284c7 100%);
            color: #ffffff;
            padding: 16px 28px;
            display: flex;
            align-items: center;
            justify-content: space-between;
            box-shadow: 0 2px 8px rgba(0,0,0,0.12);
          }
          .careflow-header h1 {
            margin: 0;
            font-size: 20px;
            font-weight: 600;
            letter-spacing: -0.025em;
            display: flex;
            align-items: center;
            gap: 8px;
          }
          .careflow-header .badge {
            background: rgba(255,255,255,0.2);
            padding: 4px 10px;
            border-radius: 12px;
            font-size: 12px;
            font-weight: 500;
          }
          .swagger-ui .topbar { display: none; }
          .swagger-ui { max-width: 1300px; margin: 0 auto; padding: 24px; }
          .swagger-ui .info { margin: 20px 0 30px 0; }
          .swagger-ui .info .title { font-size: 28px; color: #0f172a; }
          .swagger-ui .opblock { border-radius: 8px; box-shadow: 0 1px 3px rgba(0,0,0,0.05); }
          .swagger-ui .opblock-tag { font-size: 18px; font-weight: 600; border-bottom: 2px solid #e2e8f0; padding-bottom: 8px; margin-top: 24px; color: #1e293b; }
          .swagger-ui .btn { border-radius: 6px; }
        </style>
    </head>
    <body>
        <header class="careflow-header">
            <h1>🏥 CareFlow Healthcare System</h1>
            <div style="display: flex; gap: 12px; align-items: center;">
                <span class="badge">FastAPI v1.0.0</span>
                <span class="badge" style="background: #10b981; color: white;">23 Modules Active</span>
            </div>
        </header>
        <div id="swagger-ui"></div>
        <script src="/static/swagger-ui-bundle.js"></script>
        <script src="/static/swagger-ui-standalone-preset.js"></script>
        <script>
        window.onload = function() {
          const ui = SwaggerUIBundle({
            url: "/api/v1/openapi.json",
            dom_id: '#swagger-ui',
            deepLinking: true,
            presets: [
              SwaggerUIBundle.presets.apis,
              SwaggerUIStandalonePreset
            ],
            plugins: [
              SwaggerUIBundle.plugins.DownloadUrl
            ],
            layout: "BaseLayout"
          });
          window.ui = ui;
        };
        </script>
    </body>
    </html>
    """
    return HTMLResponse(content=html_content)

app.add_exception_handler(CareFlowException, exception_handler)

if settings.BACKEND_CORS_ORIGINS:
    app.add_middleware(
        CORSMiddleware,
        allow_origins=[str(origin) for origin in settings.BACKEND_CORS_ORIGINS],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time
    response.headers["X-Process-Time-Seconds"] = f"{process_time:.4f}"
    logger.info(f"Request path {request.url.path} completed in {process_time:.4f}s")
    return response

from fastapi.responses import HTMLResponse, FileResponse

@app.get("/", response_class=FileResponse, include_in_schema=False)
@app.get("/dashboard", response_class=FileResponse, include_in_schema=False)
@app.get("/app", response_class=FileResponse, include_in_schema=False)
def read_root():
    """Serves the full CareFlow Healthcare Web Application Dashboard."""
    return FileResponse("static/index.html")

@app.get("/api/status", tags=["⚡ Health & Status"])
def read_api_status():
    """System health check and operational status endpoint."""
    return {
        "application": settings.PROJECT_NAME,
        "status": "Running",
        "health": "Healthy",
        "version": "1.0.0",
        "web_portal": "/",
        "documentation": "/docs",
        "openapi_schema": f"{settings.API_V1_STR}/openapi.json",
        "active_modules_count": 23
    }

app.include_router(patient_router, prefix=settings.API_V1_STR, tags=["👤 Patients"])
app.include_router(doctor_router, prefix=settings.API_V1_STR, tags=["🩺 Doctors"])
app.include_router(appointment_router, prefix=settings.API_V1_STR, tags=["📅 Appointments"])
app.include_router(ehr_router, prefix=settings.API_V1_STR, tags=["📁 Electronic Health Records (EHR)"])
app.include_router(clinical_note_router, prefix=settings.API_V1_STR, tags=["📝 Clinical Notes"])
app.include_router(laboratory_router, prefix=settings.API_V1_STR, tags=["🔬 Laboratory & Diagnostics"])
app.include_router(prescription_router, prefix=settings.API_V1_STR, tags=["💊 Prescriptions"])
app.include_router(billing_router, prefix=settings.API_V1_STR, tags=["💳 Billing & Invoices"])
app.include_router(insurance_router, prefix=settings.API_V1_STR, tags=["🛡️ Health Insurance"])
app.include_router(pharmacy_router, prefix=settings.API_V1_STR, tags=["🏪 Pharmacy & Medications"])
app.include_router(ward_router, prefix=settings.API_V1_STR, tags=["🛏️ Wards & Bed Occupancy"])
app.include_router(telemedicine_router, prefix=settings.API_V1_STR, tags=["💻 Telemedicine & Remote Care"])
app.include_router(notification_router, prefix=settings.API_V1_STR, tags=["🔔 Alerts & Notifications"])
app.include_router(audit_log_router, prefix=settings.API_V1_STR, tags=["📜 Audit Trails"])
app.include_router(patient_portal_router, prefix=settings.API_V1_STR, tags=["🌐 Patient Portals"])
app.include_router(analytics_router, prefix=settings.API_V1_STR, tags=["📊 Hospital Analytics"])
app.include_router(procedure_router, prefix=settings.API_V1_STR, tags=["🩹 Surgical Procedures"])
app.include_router(vitals_router, prefix=settings.API_V1_STR, tags=["🫀 Patient Vitals"])
app.include_router(allergen_router, prefix=settings.API_V1_STR, tags=["⚠️ Allergies & Allergen Records"])
app.include_router(emergency_router, prefix=settings.API_V1_STR, tags=["🚨 Emergency Response"])
app.include_router(nutrition_router, prefix=settings.API_V1_STR, tags=["🍎 Diets & Nutrition Planning"])
app.include_router(immunization_router, prefix=settings.API_V1_STR, tags=["💉 Immunizations & Vaccines"])
app.include_router(security_router, prefix=settings.API_V1_STR, tags=["🔒 Security & Access Control"])

