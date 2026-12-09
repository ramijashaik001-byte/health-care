# seeder.py
"""
Database seeder script that inserts thousands of realistic records for testing and staging.
Populates mock profiles, diagnostics, appointments, laboratory results, vitals logs and billing statements.
"""
import datetime
import random
from sqlalchemy.orm import Session
from app.core.database import SessionLocal, engine, Base
from app.models.patient import PatientModel
from app.models.doctor import DoctorModel
from app.models.appointment import AppointmentModel
from app.models.ehr import EHRModel
from app.models.clinical_note import ClinicalNoteModel
from app.models.laboratory import LaboratoryModel
from app.models.prescription import PrescriptionModel
from app.models.billing import BillingModel
from app.models.insurance import InsuranceModel
from app.models.pharmacy import PharmacyModel
from app.models.ward import WardModel
from app.models.telemedicine import TelemedicineModel
from app.models.notification import NotificationModel
from app.models.audit_log import AuditLogModel
from app.models.patient_portal import PatientPortalModel
from app.models.analytics import AnalyticsModel
from app.models.procedure import ProcedureModel
from app.models.vitals import VitalsModel
from app.models.allergen import AllergenModel
from app.models.emergency import EmergencyModel
from app.models.nutrition import NutritionModel
from app.models.immunization import ImmunizationModel
from app.models.security import SecurityModel

def seed_database():
    print("Starting database seeding...")
    db = SessionLocal()
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    
    try:
        patients = []
        for i in range(1, 201):
            patient = PatientModel(
                first_name=f"PatientFirst_{i}",
                last_name=f"PatientLast_{i}",
                email=f"patient_{i}@gmail.com",
                phone=f"555-010-{i:03d}",
                date_of_birth=datetime.date(1970 + (i % 40), (i % 12) + 1, (i % 28) + 1),
                gender="Male" if i % 2 == 0 else "Female",
                address=f"{i} Healthcare Parkway, Medical District",
                blood_group=random.choice(["A+", "O+", "B-", "AB+"]),
                is_active=True
            )
            db.add(patient)
            patients.append(patient)
        db.flush()
        
        specialties = ["Cardiology", "Neurology", "Pediatrics", "Internal Medicine", "Oncology", "Orthopedics"]
        doctors = []
        for i in range(1, 31):
            doctor = DoctorModel(
                first_name=f"DoctorFirst_{i}",
                last_name=f"DoctorLast_{i}",
                email=f"doctor_{i}@careflow.com",
                phone=f"555-020-{i:03d}",
                specialty=random.choice(specialties),
                license_number=f"LIC-MD-{i:05d}",
                years_of_experience=random.randint(3, 35),
                consultation_fee=float(random.randint(100, 450)),
                is_available=True
            )
            db.add(doctor)
            doctors.append(doctor)
        db.flush()
        
        appointments = []
        for i in range(1, 401):
            pat = random.choice(patients)
            doc = random.choice(doctors)
            appointment = AppointmentModel(
                patient_id=pat.id,
                doctor_id=doc.id,
                appointment_datetime=datetime.datetime.now() + datetime.timedelta(days=random.randint(-30, 60), hours=random.randint(8, 17)),
                status=random.choice(["Scheduled", "Completed", "Cancelled", "NoShow"]),
                reason=f"Routine checkup diagnostic index {i}",
                is_telehealth=random.choice([True, False]),
                room_number=f"Room-{random.randint(101, 405)}"
            )
            db.add(appointment)
            appointments.append(appointment)
        db.flush()

        # Seed EHRs
        for i in range(1, 201):
            pat = random.choice(patients)
            doc = random.choice(doctors)
            db.add(EHRModel(
                patient_id=pat.id,
                record_date=datetime.date.today() - datetime.timedelta(days=random.randint(1, 365)),
                diagnosis=f"Clinical Diagnosis code ICD-10-M{random.randint(10, 99)}",
                treatment_plan="Patient advised standard therapy, hydration and periodic follow-up.",
                created_by_doctor_id=doc.id
            ))

        # Seed Clinical Notes
        for i in range(1, 151):
            app_obj = random.choice(appointments)
            db.add(ClinicalNoteModel(
                appointment_id=app_obj.id,
                doctor_id=app_obj.doctor_id,
                subjective="Patient reports mild intermittent discomfort for 3 days.",
                objective="Vitals stable, physical examination unremarkable.",
                assessment="Mild acute symptomatic presentation.",
                plan="Conservative treatment and lifestyle adjustments.",
                is_finalized=True
            ))

        # Seed Pharmacy Inventory
        medications = [
            ("Amoxicillin 500mg", "Amoxicillin", "Sandoz", 12.50),
            ("Metformin 850mg", "Metformin HCl", "Teva", 8.00),
            ("Lisinopril 10mg", "Lisinopril", "Mylan", 15.00),
            ("Atorvastatin 20mg", "Atorvastatin Calcium", "Pfizer", 22.00),
            ("Omeprazole 20mg", "Omeprazole", "AstraZeneca", 14.50),
            ("Ibuprofen 400mg", "Ibuprofen", "Bayer", 6.00),
            ("Paracetamol 650mg", "Acetaminophen", "GSK", 5.00),
            ("Azithromycin 250mg", "Azithromycin", "Zydus", 28.00)
        ]
        for idx, (dname, gname, mfg, price) in enumerate(medications, 1):
            db.add(PharmacyModel(
                drug_name=dname,
                generic_name=gname,
                manufacturer=mfg,
                quantity_in_stock=random.randint(100, 1500),
                unit_price=price,
                reorder_level=50,
                expiry_date=datetime.date.today() + datetime.timedelta(days=random.randint(180, 730))
            ))

        # Seed Prescriptions
        for i in range(1, 201):
            pat = random.choice(patients)
            doc = random.choice(doctors)
            med = random.choice(medications)[0]
            start = datetime.date.today() - datetime.timedelta(days=random.randint(1, 60))
            db.add(PrescriptionModel(
                patient_id=pat.id,
                doctor_id=doc.id,
                medication_name=med,
                dosage="1 tablet twice daily after meals",
                frequency="BID",
                duration="14 days",
                start_date=start,
                end_date=start + datetime.timedelta(days=14),
                is_active=True
            ))

        # Seed Billings
        for i in range(1, 201):
            pat = random.choice(patients)
            total = float(random.randint(150, 1200))
            db.add(BillingModel(
                patient_id=pat.id,
                invoice_number=f"INV-2026-{i:05d}",
                invoice_date=datetime.date.today() - datetime.timedelta(days=random.randint(1, 90)),
                total_amount=total,
                net_amount=total,
                status=random.choice(["Paid", "Unpaid", "PartiallyPaid"])
            ))

        # Seed Insurance
        ins_providers = ["CareFirst Health", "BlueCross Life", "Aetna Universal", "UnitedHealthcare", "Cigna Premier"]
        for pat in patients[:100]:
            db.add(InsuranceModel(
                patient_id=pat.id,
                provider_name=random.choice(ins_providers),
                policy_number=f"POL-HLTH-{random.randint(100000, 999999)}",
                expiry_date=datetime.date.today() + datetime.timedelta(days=random.randint(180, 730))
            ))

        # Seed Wards
        ward_types = ["General Ward", "ICU", "Pediatric Ward", "Maternity Ward", "Surgical Ward", "Cardiology Unit"]
        for idx, wtype in enumerate(ward_types, 1):
            db.add(WardModel(
                ward_name=f"Ward-{chr(64 + idx)} ({wtype})",
                ward_type=wtype,
                total_beds=30,
                occupied_beds=random.randint(10, 28),
                charge_per_day=float(random.randint(150, 850)),
                floor_number=idx
            ))

        # Seed Vitals
        for i in range(1, 251):
            pat = random.choice(patients)
            db.add(VitalsModel(
                patient_id=pat.id,
                recorded_at=datetime.datetime.now() - datetime.timedelta(days=random.randint(0, 30), hours=random.randint(1, 12)),
                temperature=round(random.uniform(97.5, 99.4), 1),
                blood_pressure_systolic=random.randint(110, 140),
                blood_pressure_diastolic=random.randint(70, 90),
                heart_rate=random.randint(60, 95)
            ))

        # Seed Allergens
        allergen_list = [("Penicillin", "Severe"), ("Peanuts", "High"), ("Pollen", "Mild"), ("Latex", "Moderate")]
        for pat in patients[:80]:
            alg = random.choice(allergen_list)
            db.add(AllergenModel(
                patient_id=pat.id,
                substance=alg[0],
                severity=alg[1]
            ))

        # Seed Emergency triage
        complaints = ["Acute chest pain", "Severe abdominal cramps", "High fever with shortness of breath", "Head injury from fall", "Laceration requiring sutures"]
        for i in range(1, 51):
            pat = random.choice(patients)
            db.add(EmergencyModel(
                patient_id=pat.id,
                incident_description=random.choice(complaints),
                location=f"Sector {random.randint(1, 12)}, City Medical Area",
                dispatch_time=datetime.datetime.now() - datetime.timedelta(hours=random.randint(1, 48)),
                triage_level=random.randint(1, 4)
            ))

        # Seed Nutrition plans
        diet_types = ["Low Sodium", "Diabetic Management", "High Protein", "Renal Diet", "Vegetarian Balanced"]
        for pat in patients[:60]:
            db.add(NutritionModel(
                patient_id=pat.id,
                plan_date=datetime.date.today(),
                diet_type=random.choice(diet_types),
                calorie_target=random.randint(1800, 2400)
            ))

        # Seed Immunizations
        vaccines = ["Influenza (Flu)", "COVID-19 Booster", "Hepatitis B", "Tetanus-Diphtheria", "MMR Vaccine"]
        for pat in patients[:90]:
            db.add(ImmunizationModel(
                patient_id=pat.id,
                vaccine_name=random.choice(vaccines),
                administered_date=datetime.date.today() - datetime.timedelta(days=random.randint(30, 700)),
                dose_number=random.choice([1, 2, 3])
            ))

        # Seed Laboratories
        lab_tests = ["Complete Blood Count (CBC)", "Basic Metabolic Panel (BMP)", "Lipid Panel", "Liver Function Tests (LFT)", "Thyroid Stimulating Hormone (TSH)", "Urinalysis", "HbA1c Glycated Hemoglobin"]
        for i in range(1, 151):
            pat = random.choice(patients)
            doc = random.choice(doctors)
            db.add(LaboratoryModel(
                patient_id=pat.id,
                test_name=random.choice(lab_tests),
                request_date=datetime.date.today() - datetime.timedelta(days=random.randint(1, 45)),
                results="Standard reference ranges within normal physiological thresholds.",
                status=random.choice(["Completed", "Pending", "InReview"]),
                performed_by=f"LabTech_{random.randint(1, 10)}"
            ))

        # Seed Telemedicine (for telehealth appointments)
        tele_appts = [a for a in appointments if a.is_telehealth]
        for app_obj in tele_appts[:50]:
            db.add(TelemedicineModel(
                appointment_id=app_obj.id,
                meeting_link=f"https://telehealth.careflow.com/room/conf-{app_obj.id:06d}",
                token=f"tok_tele_{app_obj.id}_{random.randint(1000, 9999)}",
                duration_minutes=random.choice([15, 30, 45]),
                call_quality=random.choice(["Excellent", "Good", "Satisfactory"])
            ))

        # Seed Notifications
        for i in range(1, 101):
            pat = random.choice(patients)
            db.add(NotificationModel(
                recipient_type="Patient",
                recipient_id=pat.id,
                message=f"Reminder: You have an upcoming healthcare checkup or lab result ready.",
                channel=random.choice(["SMS", "Email", "InApp"]),
                status="Sent"
            ))

        # Seed Audit Logs
        actions = ["PATIENT_RECORD_VIEWED", "PRESCRIPTION_CREATED", "BILLING_INVOICE_GENERATED", "LAB_RESULT_UPLOADED", "SECURITY_LOGIN_SUCCESS"]
        for i in range(1, 151):
            db.add(AuditLogModel(
                user_id=random.randint(1, 30),
                action=random.choice(actions),
                entity_type=random.choice(["Patient", "Billing", "Prescription", "Laboratory"]),
                entity_id=random.randint(1, 200),
                ip_address=f"192.168.1.{random.randint(10, 250)}",
                timestamp=datetime.datetime.now() - datetime.timedelta(days=random.randint(0, 15), hours=random.randint(1, 23))
            ))

        # Seed Patient Portals
        for idx, pat in enumerate(patients[:100], 1):
            db.add(PatientPortalModel(
                patient_id=pat.id,
                username=f"portal_user_{pat.id}",
                password_hash=f"pbkdf2_sha256$mock_hashed_secret_portal_{pat.id}",
                failed_login_attempts=0,
                is_locked=False
            ))

        # Seed Analytics
        reports = ["Monthly Revenue Aggregation", "Department Bed Occupancy Rate", "Daily Emergency Inflow", "Doctor Consultation Efficiency", "Pharmacy Inventory Turnover"]
        for idx, rname in enumerate(reports, 1):
            db.add(AnalyticsModel(
                report_name=rname,
                generated_at=datetime.datetime.now() - datetime.timedelta(days=random.randint(1, 30)),
                data_summary=f"Automated quarterly analytics matrix for {rname}.",
                revenue_metric=float(random.randint(25000, 150000)),
                occupancy_metric=float(random.randint(60, 95))
            ))

        # Seed Procedures
        procedures = ["Laparoscopic Appendectomy", "Cataract Extraction", "Coronary Angioplasty", "Knee Arthroscopy", "Endoscopy Diagnostic", "Skin Biopsy"]
        for i in range(1, 51):
            pat = random.choice(patients)
            doc = random.choice(doctors)
            db.add(ProcedureModel(
                patient_id=pat.id,
                doctor_id=doc.id,
                procedure_name=random.choice(procedures),
                scheduled_date=datetime.date.today() + datetime.timedelta(days=random.randint(-20, 30)),
                notes="Standard surgical protocol followed.",
                outcome="Procedure concluded successfully without complications.",
                cost=float(random.randint(800, 7500))
            ))

        # Seed Security
        roles = ["SystemAdmin", "ChiefMedicalOfficer", "SeniorDoctor", "StaffNurse", "BillingClerk", "Pharmacist"]
        for i in range(1, 31):
            db.add(SecurityModel(
                user_id=i,
                role=random.choice(roles),
                permissions="READ,WRITE,EXECUTE,REPORTING",
                last_password_change=datetime.datetime.now() - datetime.timedelta(days=random.randint(10, 90))
            ))
        
        db.commit()
        print("Database seeding completed successfully.")
    except Exception as e:
        db.rollback()
        print(f"Error seeding database: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    seed_database()
