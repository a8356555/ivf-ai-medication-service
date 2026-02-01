import random
from app.models.base import MLModel
from app.schemas.scheduling import SchedulingInput, SchedulingPrediction

class AppointmentScheduler(MLModel):
    def load(self) -> None:
        self.version = "1.0.0-velocity-heuristic"

    def predict(self, input_data: SchedulingInput) -> SchedulingPrediction:
        """
        Calculate safe interval for next visit.
        """
        lead_size = input_data.lead_follicle_size_mm
        e2 = input_data.estradiol_level
        day = input_data.cycle_day
        
        interval = 1
        priority = "ROUTINE"
        reasoning = []
        warnings = []
        
        # Safety Check: Hyperstimulation
        if e2 > 3000:
            interval = 1
            priority = "CRITICAL"
            reasoning.append("Estradiol > 3000 pg/mL requires daily monitoring for OHSS risk.")
            warnings.append("High OHSS Risk")
            
        elif lead_size >= 18:
            interval = 1
            priority = "URGENT"
            reasoning.append(f"Lead follicle {lead_size}mm is pre-ovulatory. Daily check required for trigger timing.")
            
        elif lead_size >= 14:
            # Approaching trigger window (will grow ~2mm/day -> 18mm in 2 days)
            interval = 2
            reasoning.append(f"Lead follicle {lead_size}mm. Expect reach 18mm in ~2 days.")
            
        elif lead_size >= 10:
            # Mid-stimulation
            interval = 2
            reasoning.append(f"Standard growth phase ({lead_size}mm).")
            
        else:
            # Early stimulation (<10mm)
            if day < 5:
                interval = 3
                reasoning.append("Early follicular phase. Slow growth expected.")
            else:
                interval = 2
                reasoning.append("Small follicles but mid-cycle. Monitor in 2 days.")

        return SchedulingPrediction(
            prediction_id=f"sched_{random.randint(10000,99999)}",
            model_version=self.version,
            days_until_next_visit=interval,
            visit_priority=priority,
            explanation=" ".join(reasoning),
            warning_flags=warnings
        )
