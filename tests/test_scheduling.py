from app.schemas.prediction import PatientProfile
from app.schemas.scheduling import SchedulingInput
from app.logic.scheduling import AppointmentScheduler

def test_scheduling_early_phase():
    scheduler = AppointmentScheduler()
    scheduler.load()
    
    input_data = SchedulingInput(
        patient=PatientProfile(age=30, bmi=20),
        cycle_day=3,
        lead_follicle_size_mm=8.0, # < 10mm
        estradiol_level=200
    )
    
    result = scheduler.predict(input_data)
    assert result.days_until_next_visit == 3
    assert result.visit_priority == "ROUTINE"

def test_scheduling_late_phase():
    scheduler = AppointmentScheduler()
    scheduler.load()
    
    input_data = SchedulingInput(
        patient=PatientProfile(age=30, bmi=20),
        cycle_day=9,
        lead_follicle_size_mm=19.0, # > 18mm
        estradiol_level=2000
    )
    
    result = scheduler.predict(input_data)
    assert result.days_until_next_visit == 1
    assert result.visit_priority == "URGENT"

def test_scheduling_high_risk():
    scheduler = AppointmentScheduler()
    scheduler.load()
    
    input_data = SchedulingInput(
        patient=PatientProfile(age=30, bmi=20),
        cycle_day=8,
        lead_follicle_size_mm=14.0, 
        estradiol_level=3500 # > 3000 -> Critical
    )
    
    result = scheduler.predict(input_data)
    assert result.days_until_next_visit == 1
    assert result.visit_priority == "CRITICAL"
    assert "High OHSS Risk" in result.warning_flags
