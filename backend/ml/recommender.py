"""
Hybrid Recommendation Engine
==============================
Provides personalized burnout intervention suggestions using:
  1. Rule-based logic (threshold-driven tips)
  2. Data-driven insights (SHAP top factors)
"""


# ── Rule-based Suggestions ───────────────────────────────────────
RULES = {
    "sleep_hours": {
        "threshold": lambda v: v < 6,
        "suggestions": [
            "🛏️ Aim for 7–8 hours of sleep. Set a consistent bedtime.",
            "📵 Avoid screens 30 minutes before bed to improve sleep quality.",
            "🧘 Try a short relaxation routine before sleeping.",
        ],
    },
    "stress_level": {
        "threshold": lambda v: v > 7,
        "suggestions": [
            "🧘 Practice daily mindfulness or meditation (even 10 minutes helps).",
            "📝 Try journaling to process stressful thoughts.",
            "💬 Talk to a counselor or trusted friend about your stress.",
        ],
    },
    "physical_activity": {
        "threshold": lambda v: v < 2,
        "suggestions": [
            "🏃 Start with 20-minute walks daily — movement reduces cortisol.",
            "🧗 Try a group sport or fitness class for motivation.",
            "🚴 Cycle or walk to campus instead of driving.",
        ],
    },
    "screen_time": {
        "threshold": lambda v: v > 6,
        "suggestions": [
            "📱 Use app timers to limit recreational screen time.",
            "👁️ Follow the 20-20-20 rule: every 20 min, look 20 ft away for 20 sec.",
            "📖 Replace 30 minutes of screen time with reading or a hobby.",
        ],
    },
    "social_interaction": {
        "threshold": lambda v: v < 3,
        "suggestions": [
            "👥 Join a study group or club to increase social contact.",
            "☕ Schedule regular catch-ups with friends.",
            "🤝 Volunteer for campus events to build connections.",
        ],
    },
    "study_hours": {
        "threshold": lambda v: v > 10,
        "suggestions": [
            "⏰ Use the Pomodoro technique: 25 min focus, 5 min break.",
            "📋 Prioritize tasks — not everything needs equal effort.",
            "🎯 Set clear study goals to avoid diminishing returns.",
        ],
    },
    "attendance": {
        "threshold": lambda v: v < 60,
        "suggestions": [
            "📚 Attending classes improves understanding and reduces last-minute cramming.",
            "🗓️ Set class reminders and prepare materials the night before.",
            "👨‍🏫 Speak with professors about any barriers to attendance.",
        ],
    },
    "assignments_per_week": {
        "threshold": lambda v: v > 7,
        "suggestions": [
            "📊 Break large assignments into smaller daily tasks.",
            "🗂️ Use a planner or task app to track deadlines.",
            "🤝 Ask for deadline extensions if workload is overwhelming.",
        ],
    },
    "cgpa": {
        "threshold": lambda v: v < 5,
        "suggestions": [
            "📖 Consider academic tutoring or study groups.",
            "🏫 Visit your academic advisor for course planning help.",
            "💡 Focus on understanding concepts rather than memorization.",
        ],
    },
}


def get_rule_based_suggestions(features: dict) -> list:
    """
    Generate rule-based suggestions based on feature thresholds.

    Args:
        features: Dictionary of raw feature values.

    Returns:
        List of suggestion strings.
    """
    suggestions = []

    for feature_name, rule in RULES.items():
        value = features.get(feature_name)
        if value is not None and rule["threshold"](value):
            # Pick the most relevant suggestion (first one)
            suggestions.append(rule["suggestions"][0])

    return suggestions


def get_data_driven_suggestions(top_factors: list, features: dict) -> list:
    """
    Generate suggestions based on SHAP-identified top contributing factors.

    Args:
        top_factors: List of feature names contributing most to burnout.
        features: Dictionary of raw feature values.

    Returns:
        List of targeted suggestion strings.
    """
    suggestions = []

    for factor in top_factors[:3]:  # Focus on top 3 factors
        if factor in RULES:
            rule = RULES[factor]
            value = features.get(factor)
            if value is not None and rule["threshold"](value):
                # Add all suggestions for high-impact factors
                for s in rule["suggestions"][1:]:  # Skip first (already in rule-based)
                    suggestions.append(s)

    return suggestions


def get_recommendations(features: dict, top_factors: list = None) -> dict:
    """
    Generate hybrid recommendations combining rule-based and data-driven approaches.

    Args:
        features: Dictionary of raw student feature values.
        top_factors: Optional list of SHAP-identified top contributing factors.

    Returns:
        Dictionary with categorized suggestions.
    """
    rule_suggestions = get_rule_based_suggestions(features)
    data_suggestions = get_data_driven_suggestions(top_factors or [], features)

    # Deduplicate while preserving order
    all_suggestions = []
    seen = set()
    for s in rule_suggestions + data_suggestions:
        if s not in seen:
            all_suggestions.append(s)
            seen.add(s)

    # Categorize
    urgent = [s for s in all_suggestions if any(kw in s for kw in ["⚠️", "immediately", "overwhelming"])]
    important = all_suggestions[:5]  # Top 5 suggestions
    general = all_suggestions[5:] if len(all_suggestions) > 5 else []

    return {
        "urgent": urgent,
        "important": important,
        "general": general,
        "total_suggestions": len(all_suggestions),
        "all_suggestions": all_suggestions,
    }
