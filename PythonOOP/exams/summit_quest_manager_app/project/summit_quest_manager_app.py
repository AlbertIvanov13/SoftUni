from typing import List
from project.climbers.arctic_climber import ArcticClimber
from project.climbers.base_climber import BaseClimber
from project.climbers.summit_climber import SummitClimber
from project.peaks.arctic_peak import ArcticPeak
from project.peaks.base_peak import BasePeak
from project.peaks.summit_peak import SummitPeak


class SummitQuestManagerApp:

    def __init__(self):
        self.climbers: list[BaseClimber] = []
        self.peaks: list[BasePeak] = []

    def register_climber(self, climber_type: str, climber_name: str):
        valid_climbers = {"ArcticClimber": ArcticClimber, "SummitClimber": SummitClimber}
        if climber_type not in valid_climbers:
            return f"{climber_type} doesn't exist in our register."
        check_climber = next((c for c in self.climbers if c.name == climber_name), None)
        if check_climber:
            return f"{climber_name} has been already registered."
        climber = valid_climbers[climber_type](climber_name)
        self.climbers.append(climber)
        return f"{climber_name} is successfully registered as a {climber_type}."

    def peak_wish_list(self, peak_type: str, peak_name: str, peak_elevation: int):
        valid_peaks = {"ArcticPeak": ArcticPeak, "SummitPeak": SummitPeak}
        if peak_type not in valid_peaks:
            return f"{peak_type} is an unknown type of peak."
        peak = valid_peaks[peak_type](peak_name, peak_elevation)
        self.peaks.append(peak)
        return f"{peak_name} is successfully added to the wish list as a {peak_type}."

    def check_gear(self, climber_name: str, peak_name: str, gear: List[str]):
        climber = next((c for c in self.climbers if c.name == climber_name), None)
        peak = next((p for p in self.peaks if p.name == peak_name), None)
        recommended_gear = peak.get_recommended_gear()

        missing_gears = []
        for g in recommended_gear:
            if g not in gear:
                missing_gears.append(g)
                climber.is_prepared = False

        ordered_missing = sorted(missing_gears, key=lambda x: x)
        if not climber.is_prepared and len(missing_gears) > 0:
            return f"{climber_name} is not prepared to climb {peak_name}. Missing gear: {', '.join(map(str, ordered_missing))}."
        return f"{climber_name} is prepared to climb {peak_name}."

    def perform_climbing(self, climber_name: str, peak_name: str):
        climber = next((c for c in self.climbers if c.name == climber_name), None)
        if not climber:
            return f"Climber {climber_name} is not registered yet."
        peak = next((p for p in self.peaks if p.name == peak_name), None)
        if not peak:
            return f"Peak {peak_name} is not part of the wish list."
        if climber.can_climb() and climber.is_prepared:
            climber.climb(peak)
            return f"{climber_name} conquered {peak_name} whose difficulty level is {peak.difficulty_level}."
        if not climber.is_prepared:
            return f"{climber_name} will need to be better prepared next time."
        climber.rest()
        return f"{climber_name} needs more strength to climb {peak_name} and is therefore taking some rest."

    def get_statistics(self):
        result = []
        climbers = [c for c in self.climbers if len(c.conquered_peaks) > 0]
        ordered_climbers = sorted(climbers, key=lambda x: (-len(x.conquered_peaks), x.name))
        peaks = []
        for c in self.climbers:
            for p in c.conquered_peaks:
                if p not in peaks:
                    peaks.append(p)
        result.append(f"Total climbed peaks: {len(peaks)}")
        result.append("**Climber's statistics:**")
        for climber in ordered_climbers:
            result.append(str(climber))

        return "\n".join(result).strip()