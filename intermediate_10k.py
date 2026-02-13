
from workouts import workout_map

schedule = [
    ["at1", "at2", "rest", "threshold", "at2", "rest", "rest"],
    ["at1", "at2", "rest", "threshold", "at3", "rest", "rest"],
    ["at2", "at2", "rest", "threshold", "at3", "rest", "rest"],
    ["at2", "at2", "rest", "threshold", "at3", "rest", "rest"],
    ["at2", "at2", "rest", "threshold", "at4", "rest", "rest"],
    ["at2", "at2", "rest", "threshold", "at4", "rest", "rest"],
    ["at3", "at2", "rest", "threshold", "at4", "rest", "rest"],
    ["at3", "at2", "rest", "threshold", "at5", "rest", "rest"],
    ["at3", "at2", "rest", "threshold", "at5", "rest", "rest"],
    ["at3", "at2", "rest", "threshold", "at5", "rest", "rest"],
    ["at2", "at2", "rest", "threshold", "at4", "rest", "rest"],
    ["at2", "threshold", "rest", "at2", "rest", "rest", "10k"]
]
weekly_mileage = [20, 22, 24, 25, 27, 28, 30, 30, 32, 32, 34, 35]
days_of_week = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

from workouts import workout_map, build_at_run

def generate_intermediate_10k_plan():
    plan = {
        "name": "Intermediate 10K Training Plan",
        "duration_weeks": len(schedule),
        "weeks": []
    }

    for week_num, week_schedule in enumerate(schedule, start=1):
        current_week_mileage = weekly_mileage[week_num - 1]
        days = []

        for day_name, workout_key in zip(days_of_week, week_schedule):
            if workout_key == "10k":
                workout = {"type": "Race Day", "description": "10K Race", "base_duration": None}

            elif workout_key.startswith("at"):  # handle dynamic AT runs
                level = int(workout_key[-1])
                workout = build_at_run(level, current_week_mileage)

            elif workout_key in workout_map:
                workout = workout_map[workout_key]

            else:
                workout = {
                    "type": "Unknown",
                    "description": f"No workout found for '{workout_key}'",
                    "base_duration": None
                }

            days.append({"day": day_name, "workout": workout})

        plan["weeks"].append({
            "week": week_num,
            "weekly_mileage": current_week_mileage,
            "days": days
        })

    return plan

print("intermediate_10k_plan loaded successfully")