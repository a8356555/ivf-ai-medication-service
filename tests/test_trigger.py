from app.schemas.prediction import PatientProfile
from app.schemas.trigger import TriggerInput
from app.logic.trigger import TriggerOptimizer

def test_trigger_high_risk():
    optimizer = TriggerOptimizer()
    optimizer.load()
    
    input_data = TriggerInput(
        patient=PatientProfile(age=30, bmi=20, amh=5.0, afc=25),
        current_estradiol=4000, # Very High
        follicles_gt_11mm=20,
        follicles_gt_17mm=10
    )
    
    result = optimizer.predict(input_data)
    assert result.trigger_type == "GnRH Agonist"
    assert "HIGH RISK" in result.ohss_risk_assessment

def test_trigger_standard():
    optimizer = TriggerOptimizer()
    optimizer.load()
    
    input_data = TriggerInput(
        patient=PatientProfile(age=30, bmi=20, amh=2.0, afc=15),
        current_estradiol=2000,
        follicles_gt_11mm=10,
        follicles_gt_17mm=5
    )
    
    result = optimizer.predict(input_data)
    assert result.trigger_type == "HCG"
