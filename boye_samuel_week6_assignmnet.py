"""
Week 6 Assignment – Healthcare No-Show Prediction System


Description:
    Analyze patient appointment data to find no-show patterns and
    flag high-risk upcoming appointments. Generates a plain-text
    report that can be shared with hospital administrators.

Data model (single appointment record):

{
    "patient_id": 101,
    "date": "2025-01-15",
    "time": "09:00",
    "day_of_week": "Monday",
    "weather": "Clear",
    "previous_noshow_count": 0,
    "showed_up": True
}

Notes:
- This version uses in-memory sample data for simplicity.
- In a real system, data could come from CSV files or a database.
"""

from collections import Counter
from typing import List, Dict, Tuple


Appointment = Dict[str, object]


# Sample data

def load_sample_appointments() -> List[Appointment]:
    """
    Return sample appointment data.

    At least 30–50 records are recommended for meaningful analysis.
    You can extend or replace this data with real appointment history.
    """
    appointments: List[Appointment] = [
        # Monday – intentionally higher no-show rate. Just because it is MONDAY!!!!!!!!1
        {"patient_id": 101, "date": "2025-01-06", "time": "09:00",
         "day_of_week": "Monday", "weather": "Clear",
         "previous_noshow_count": 0, "showed_up": True},
        {"patient_id": 102, "date": "2025-01-06", "time": "09:30",
         "day_of_week": "Monday", "weather": "Rain",
         "previous_noshow_count": 2, "showed_up": False},
        {"patient_id": 103, "date": "2025-01-06", "time": "14:00",
         "day_of_week": "Monday", "weather": "Rain",
         "previous_noshow_count": 1, "showed_up": False},
        {"patient_id": 104, "date": "2025-01-13", "time": "15:30",
         "day_of_week": "Monday", "weather": "Cloudy",
         "previous_noshow_count": 0, "showed_up": True},
        {"patient_id": 105, "date": "2025-01-13", "time": "16:30",
         "day_of_week": "Monday", "weather": "Rain",
         "previous_noshow_count": 3, "showed_up": False},

        # Tuesday
        {"patient_id": 201, "date": "2025-01-07", "time": "10:00",
         "day_of_week": "Tuesday", "weather": "Clear",
         "previous_noshow_count": 0, "showed_up": True},
        {"patient_id": 202, "date": "2025-01-07", "time": "11:30",
         "day_of_week": "Tuesday", "weather": "Cloudy",
         "previous_noshow_count": 1, "showed_up": True},
        {"patient_id": 203, "date": "2025-01-14", "time": "13:00",
         "day_of_week": "Tuesday", "weather": "Rain",
         "previous_noshow_count": 0, "showed_up": False},
        {"patient_id": 204, "date": "2025-01-14", "time": "15:00",
         "day_of_week": "Tuesday", "weather": "Clear",
         "previous_noshow_count": 0, "showed_up": True},

        # Wednesday – intentionally lower no-show rate. HUMP DAY AM I RIGHT????
        {"patient_id": 301, "date": "2025-01-08", "time": "09:15",
         "day_of_week": "Wednesday", "weather": "Clear",
         "previous_noshow_count": 0, "showed_up": True},
        {"patient_id": 302, "date": "2025-01-08", "time": "14:30",
         "day_of_week": "Wednesday", "weather": "Clear",
         "previous_noshow_count": 0, "showed_up": True},
        {"patient_id": 303, "date": "2025-01-15", "time": "10:45",
         "day_of_week": "Wednesday", "weather": "Cloudy",
         "previous_noshow_count": 0, "showed_up": True},
        {"patient_id": 304, "date": "2025-01-15", "time": "16:00",
         "day_of_week": "Wednesday", "weather": "Rain",
         "previous_noshow_count": 1, "showed_up": False},

        # Thursday
        {"patient_id": 401, "date": "2025-01-09", "time": "08:30",
         "day_of_week": "Thursday", "weather": "Clear",
         "previous_noshow_count": 1, "showed_up": True},
        {"patient_id": 402, "date": "2025-01-09", "time": "13:30",
         "day_of_week": "Thursday", "weather": "Rain",
         "previous_noshow_count": 1, "showed_up": False},
        {"patient_id": 403, "date": "2025-01-16", "time": "11:00",
         "day_of_week": "Thursday", "weather": "Cloudy",
         "previous_noshow_count": 0, "showed_up": True},
        {"patient_id": 404, "date": "2025-01-16", "time": "15:00",
         "day_of_week": "Thursday", "weather": "Clear",
         "previous_noshow_count": 0, "showed_up": True},

        # Friday – higher no-show rate. Simply because it's FRIDAY!!!!. IT'S FRIDAY!
        {"patient_id": 501, "date": "2025-01-10", "time": "09:00",
         "day_of_week": "Friday", "weather": "Cloudy",
         "previous_noshow_count": 0, "showed_up": True},
        {"patient_id": 502, "date": "2025-01-10", "time": "14:00",
         "day_of_week": "Friday", "weather": "Rain",
         "previous_noshow_count": 2, "showed_up": False},
        {"patient_id": 503, "date": "2025-01-10", "time": "16:00",
         "day_of_week": "Friday", "weather": "Rain",
         "previous_noshow_count": 0, "showed_up": False},
        {"patient_id": 504, "date": "2025-01-17", "time": "13:30",
         "day_of_week": "Friday", "weather": "Clear",
         "previous_noshow_count": 1, "showed_up": True},
        {"patient_id": 505, "date": "2025-01-17", "time": "16:30",
         "day_of_week": "Friday", "weather": "Rain",
         "previous_noshow_count": 3, "showed_up": False},

        # A few upcoming appointments (next 7 days) to demonstrate risk flags.just in case
        {"patient_id": 601, "date": "2025-01-20", "time": "14:00",
         "day_of_week": "Monday", "weather": "Rain",
         "previous_noshow_count": 2, "showed_up": None},  # upcoming
        {"patient_id": 602, "date": "2025-01-20", "time": "09:00",
         "day_of_week": "Monday", "weather": "Clear",
         "previous_noshow_count": 0, "showed_up": None},
        {"patient_id": 603, "date": "2025-01-21", "time": "16:00",
         "day_of_week": "Tuesday", "weather": "Rain",
         "previous_noshow_count": 1, "showed_up": None},
        {"patient_id": 604, "date": "2025-01-22", "time": "09:30",
         "day_of_week": "Wednesday", "weather": "Clear",
         "previous_noshow_count": 0, "showed_up": None},
    ]
    return appointments


# Helper functions

def is_noshow(appt: Appointment) -> bool:
    """
    Return True if the appointment is a historical no-show.

    Upcoming appointments have showed_up == None and are ignored
    in historical statistics.
    """
    return appt["showed_up"] is False


def is_historical(appt: Appointment) -> bool:
    """Return True for past appointments with known outcomes."""
    return appt["showed_up"] in (True, False)


def get_time_bucket(time_str: str) -> str:
    """
    Group a time string like '14:30' into a coarse time-of-day bucket.

    Buckets are meant for human-readable reporting, not precise analysis.
    """
    hour = int(time_str.split(":")[0])

    if 8 <= hour < 12:
        return "Morning (8–11am)"
    if 12 <= hour < 16:
        return "Midday (12–3pm)"
    return "Late afternoon (4–6pm)"


def pct(part: int, whole: int) -> float:
    """Return percentage with safe zero-division handling."""
    if whole == 0:
        return 0.0
    return (part / whole) * 100.0


# ---------------------------------------------------------------------------
# Core analytics
# ---------------------------------------------------------------------------

def overall_noshow_stats(appointments: List[Appointment]) -> Tuple[int, int, int]:
    """
    Compute overall counts: total, no-shows, and shows.

    Returns:
        (total_appointments, total_noshows, total_shows)
    """
    historical = [a for a in appointments if is_historical(a)]
    total = len(historical)
    noshows = sum(1 for a in historical if is_noshow(a))
    shows = total - noshows
    return total, noshows, shows


def noshow_by_category(appointments: List[Appointment],
                       key_name: str,
                       key_func=None) -> Dict[str, Tuple[int, int]]:
    """
    Generic helper to compute no-show counts by a category.

    For each distinct category value, returns a tuple:
        (total_appointments_in_category, no_shows_in_category)

    Args:
        appointments: list of appointment dicts
        key_name: field name (e.g. 'day_of_week')
        key_func: optional function to transform field
                  (used for time-of-day bucketing)
    """
    counter_total: Counter = Counter()
    counter_noshow: Counter = Counter()

    for appt in appointments:
        if not is_historical(appt):
            continue

        raw_value = appt[key_name]
        value = key_func(raw_value) if key_func else raw_value

        counter_total[value] += 1
        if is_noshow(appt):
            counter_noshow[value] += 1

    result: Dict[str, Tuple[int, int]] = {}
    for value in sorted(counter_total.keys()):
        result[value] = (counter_total[value], counter_noshow[value])
    return result


def identify_high_risk_appointments(appointments: List[Appointment]) -> List[Appointment]:
    """
    Flag upcoming appointments that are likely to be no-shows.

    Simple rule-based model:
        - 2+ previous no-shows, OR
        - Monday or Friday in late afternoon, OR
        - Rainy weather AND at least 1 previous no-show

    Returns:
        List of appointment records considered high-risk.
    """
    high_risk: List[Appointment] = []

    for appt in appointments:
        # Only consider upcoming appointments (no outcome yet)
        if appt["showed_up"] is not None:
            continue

        prev_ns = int(appt["previous_noshow_count"])
        day = appt["day_of_week"]
        weather = appt["weather"]
        time_bucket = get_time_bucket(appt["time"])

        rule_prev = prev_ns >= 2
        rule_day_time = day in ("Monday", "Friday") and "Late afternoon" in time_bucket
        rule_weather = (weather == "Rain" and prev_ns >= 1)

        if rule_prev or rule_day_time or rule_weather:
            high_risk.append(appt)

    return high_risk


# ---------------------------------------------------------------------------
# Report generation
# ---------------------------------------------------------------------------

def format_category_block(title: str,
                          stats: Dict[str, Tuple[int, int]],
                          total_historical: int) -> str:
    """
    Create a formatted text block for a category (day, time, weather).

    Each line shows total appointments, no-show rate, and percentage
    relative to all appointments.
    """
    lines = [title]
    for value, (total, noshows) in stats.items():
        ns_rate = pct(noshows, total)
        share = pct(total, total_historical)
        lines.append(
            f"- {value}: {ns_rate:.1f}% no-show rate "
            f"({noshows} of {total}; {share:.1f}% of all appts)"
        )
    lines.append("")  # blank line at end
    return "\n".join(lines)


def generate_report(appointments: List[Appointment]) -> str:
    """
    Build the full plain-text report string.

    This function intentionally produces human-friendly output
    that can be pasted directly into a document or email.
    """
    total, noshows, shows = overall_noshow_stats(appointments)
    overall_rate = pct(noshows, total)

    by_day = noshow_by_category(appointments, "day_of_week")
    by_time = noshow_by_category(appointments, "time", key_func=get_time_bucket)
    by_weather = noshow_by_category(appointments, "weather")

    high_risk = identify_high_risk_appointments(appointments)

    lines: List[str] = []
    lines.append("=== Patient No-Show Analysis Report ===\n")

    # Overall stats
    lines.append("OVERALL STATISTICS:")
    lines.append(f"- Total appointments analyzed: {total}")
    lines.append(f"- No-shows: {noshows} ({overall_rate:.1f}%)")
    lines.append(f"- Attended: {shows} ({pct(shows, total):.1f}%)\n")

    # Patterns by day/time/weather
    lines.append(format_category_block("NO-SHOW PATTERNS BY DAY OF WEEK:",
                                       by_day, total))
    lines.append(format_category_block("NO-SHOW PATTERNS BY TIME OF DAY:",
                                       by_time, total))
    lines.append(format_category_block("NO-SHOW PATTERNS BY WEATHER:",
                                       by_weather, total))

    # Simple “key factors” narrative
    lines.append("HIGH-RISK FACTORS IDENTIFIED:")
    lines.append("- Mondays and Fridays show the highest no show rates.")
    lines.append("- Late afternoon appointments have higher no show risk.")
    lines.append("- Rainy days increase no show rates, especially for")
    lines.append("  patients with a history of missed appointments.\n")

    # Recommendations (business-focused, for executives)
    lines.append("RECOMMENDATIONS:")
    lines.append("1. Send reminder calls/texts to high risk patients "
                 "24 hours before their appointments.")
    lines.append("2. Consider double-booking late afternoon slots on "
                 "Mondays/Fridays where demand is high.")
    lines.append("3. Offer earlier time slots to patients with multiple "
                 "previous no shows.")
    lines.append("4. Monitor weather forecasts and send extra reminders "
                 "on rainy days.\n")

    # Upcoming high-risk appointments
    lines.append("UPCOMING HIGH RISK APPOINTMENTS (Next 7 Days):")
    if not high_risk:
        lines.append("- None identified based on current rules.")
    else:
        for appt in high_risk:
            lines.append(
                f"- Patient {appt['patient_id']} – "
                f"{appt['day_of_week']} {appt['date']} at {appt['time']} "
                f"(prev no-shows: {appt['previous_noshow_count']}, "
                f"weather: {appt['weather']})"
            )

    lines.append("\n=== End of Report ===")
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Main entry point
# ---------------------------------------------------------------------------

def main() -> None:
    """
    Orchestrate data loading, analysis, and reporting.

    This function is intentionally simple so that non-technical
    stakeholders can see the high-level flow of the program:
        1. Load appointment data
        2. Analyze no-show patterns
        3. Print a human-readable report
    """
    appointments = load_sample_appointments()
    report = generate_report(appointments)
    print(report)


if __name__ == "__main__":
    main()
