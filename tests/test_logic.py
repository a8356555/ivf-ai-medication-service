from app.logic.pipelines import CascadingDoseAdjustment, AgeBasedStrategy
from app.schemas.prediction import PatientProfile, DoseAdjustmentRequest, CycleContext

def test_cascading_pipeline_no_change():
    pipeline = CascadingDoseAdjustment()
    pipeline.load()
    
    # Create input where E2 is normal (e.g. 150*10 = 1500)
    req = DoseAdjustmentRequest(
        patient=PatientProfile(age=30, bmi=20),
        context=CycleContext(
            current_dose=150, 
            estradiol_level=1500, 
            follicle_count_10mm=10
        )
    )
    
    result = pipeline.predict(req)
    assert result.recommended_dose == 150 # No change
    assert "No dose change" in result.reasoning

def test_cascading_pipeline_with_change():
    pipeline = CascadingDoseAdjustment()
    pipeline.load()
    
    # E2 very high -> needs reduction
    req = DoseAdjustmentRequest(
        patient=PatientProfile(age=30, bmi=20),
        context=CycleContext(
            current_dose=200, 
            estradiol_level=3500, # > 3000 -> -75
            follicle_count_10mm=10
        )
    )
    
    result = pipeline.predict(req)
    assert result.recommended_dose == 125.0
    assert "adjusted by" in result.reasoning

def test_age_strategy_routing():
    strategy = AgeBasedStrategy()
    strategy.load()
    
    # Young patient
    p_young = PatientProfile(age=25, bmi=20)
    res_young = strategy.predict(p_young)
    assert "[Standard Model]" in res_young.reasoning
    
    # Older patient
    p_old = PatientProfile(age=40, bmi=20)
    res_old = strategy.predict(p_old)
    assert "[AMA Model]" in res_old.reasoning
