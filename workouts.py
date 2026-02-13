at = {
    "type": "Aerobic Threshold",
    "intensity": 1,
    "duration_multiplier": 0.05,
    "description": "easy aerobic run",

}

rec = {
    "type": "Recovery Run",
    "intensity": 0,
    "duration_mulitplier": 0.03,
    "description": "very slow recovery run",
 
 }
vo2_1 = {
    "type": "VO2 Max Intervals",
    "intensity": 3,
    "base_duration": 28,
    "description": "4x4min hard effort with 3min recovery"
}
vo2_2 = {
    "type": "VO2 max intervals",
    "intensity": 3,
    "base_duration": 25,
    "description": "5x3min hard effort with 2min recovery"
}
vo2_3 = {
    "type": "VO2 max intervals",
    "intensity": 3,
    "base_duration": 20,
    "description": "5x3min hard effort with 2min recovery"
}
LT_1 = {
    "type": "Sustained Tempo",
    "intensity": 2,
    "base_duration": 10,
    "description": "10min comfortably hard effort"
}
LT_2 = {
    "type": "tempo intervals",
    "intensity": 2,
    "base_duration": 12,
    "description": "2x5min comfortably hard effort with 2min recovery"
}
LT_3 = {
    "type": "threshold intervals",
    "intensity": 2,
    "base_duration": 24,
    "description": "6x2min hard effort with 2min recovery"
}
IT_1 = {
    "type": "Intensive Tempo",
    "intensity": 2,
    "base_duration": 9,
    "description": "6x30sec sprint with 1min recovery"
}
IT_2 = {
    "type": "intensive tempo",
    "intensity": 2,
    "base_duration": 10,
    "description": "6x20sec hill sprint with jog back recovery"
}

def build_at_run(level, weekly_mileage):
    """
    level: 1-5
    weekly_mileage: total mileage for the week
    """
    duration = weekly_mileage * (0.05 * level)  # AT1 = 5% W, AT2 = 10% W, etc.
    
    return {
        "type": f"AT{level} - {at['type']}",
        "intensity": at["intensity"],
        "duration": duration,
        "description": at["description"]
    }

def build_rec_run(level, weekly_mileage):
    """
    level: 1-5
    weekly_mileage: total mileage for the week
    """
    duration = weekly_mileage * (0.03 * level)  # AT1 = 5% W, AT2 = 10% W, etc.
    
    return {
        "type": f"REC{level} - {rec['type']}",
        "intensity": rec["intensity"],
        "duration": duration,
        "description": rec["description"]
    }

workout_map = {
    "vo2": vo2_1,      # Later: rotate vo2_1, vo2_2, vo2_3
    "threshold": LT_1,  # Later: rotate LT_1, LT_2, LT_3
    "speed": IT_1,   # Later: rotate IT_1, IT_2
    "rest": {"type": "Rest", "description": "Recovery day", "base_duration": None}
}
print("workouts loaded successfully")

