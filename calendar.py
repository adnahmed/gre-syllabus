from __future__ import annotations

import uuid
from datetime import date, datetime, time, timedelta, timezone


# =========================
# User-configurable settings
# =========================
START_DATE = "2026-02-24"  # YYYY-MM-DD
OUTPUT_FILE = "study_plan.ics"

# =====================================================================
# PASTE / EDIT YOUR 25-DAY PLAN DICTIONARIES BELOW (exactly 25 entries)
# Each dict should have:
# day, phase, quant_review_focus, practice_timed_work, evaluate_focus,
# cr_logical_verbal, awa_issue_essay, milestone
# =====================================================================
STUDY_PLAN_DAYS = [
    {
        "day": 1,
        "phase": "Foundation + Diagnostic",
        "quant_review_focus": "Diagnostic day",
        "practice_timed_work": "ETS PowerPrep 1 full-length mock (strict timing)",
        "evaluate_focus": "Review every miss; identify weak topics/types; start Mistake_Log",
        "cr_logical_verbal": "Light verbal review only; note weak RC/TC/SE/CR patterns",
        "awa_issue_essay": "Outline only on grewritingprep.org",
        "milestone": "Mock 1 (official diagnostic)",
    },
    {
        "day": 2,
        "phase": "Foundation + Diagnostic",
        "quant_review_focus": "Kaplan: Number Properties",
        "practice_timed_work": "Manhattan 5lb number properties / integer drills",
        "evaluate_focus": "Redo misses untimed; write one-line lessons",
        "cr_logical_verbal": "Princeton verbal overview + Magoosh vocab strategy; 20 TC/SE",
        "awa_issue_essay": "Timed 30-min Issue essay",
        "milestone": "",
    },
    {
        "day": 3,
        "phase": "Foundation + Diagnostic",
        "quant_review_focus": "Kaplan: Fractions / Decimals / Percent",
        "practice_timed_work": "Manhattan fractions/ratios/percent drills",
        "evaluate_focus": "Formula recap + classify mistakes (concept/setup/arithmetic)",
        "cr_logical_verbal": "Magoosh TC/SE strategy; 25 TC/SE + 10 logical verbal",
        "awa_issue_essay": "Outline + intro/body practice",
        "milestone": "",
    },
    {
        "day": 4,
        "phase": "Foundation + Diagnostic",
        "quant_review_focus": "Kaplan: Ratios / Averages / % change",
        "practice_timed_work": "Manhattan word problems on these topics",
        "evaluate_focus": "Build quick percent/ratio formula sheet",
        "cr_logical_verbal": "Princeton RC shortcuts; 2 short RC + 15 TC/SE",
        "awa_issue_essay": "Timed Issue essay (thesis + examples)",
        "milestone": "",
    },
    {
        "day": 5,
        "phase": "Foundation + Diagnostic",
        "quant_review_focus": "Kaplan: Algebra foundations",
        "practice_timed_work": "Manhattan algebra drills",
        "evaluate_focus": "Log algebra miss patterns (translation/sign/manipulation)",
        "cr_logical_verbal": "Magoosh RC main idea/inference; 2 RC sets + 10 logical verbal",
        "awa_issue_essay": "3 quick outlines (10 min each)",
        "milestone": "",
    },
    {
        "day": 6,
        "phase": "Foundation + Diagnostic",
        "quant_review_focus": "Kaplan: Inequalities / Exponents / Roots",
        "practice_timed_work": "Manhattan inequalities/exponents practice",
        "evaluate_focus": "Redo hardest 15; note traps",
        "cr_logical_verbal": "20 TC/SE + 1 long RC passage; vocab update",
        "awa_issue_essay": "Timed Issue essay + self-review",
        "milestone": "",
    },
    {
        "day": 7,
        "phase": "Foundation + Diagnostic",
        "quant_review_focus": "Kaplan: Quadratics + translating words",
        "practice_timed_work": "Manhattan mixed algebra timed set",
        "evaluate_focus": "Weekly Quant review: revisit all misses from Days 2–6",
        "cr_logical_verbal": "ETS OG small verbal set; review explanations",
        "awa_issue_essay": "1 outline + build example bank",
        "milestone": "Weekly audit #1",
    },
    {
        "day": 8,
        "phase": "Data Analysis + Verbal Logic",
        "quant_review_focus": "Kaplan: Statistics + data tables",
        "practice_timed_work": "Manhattan stats/data-analysis drills",
        "evaluate_focus": "Make stats cheat-sheet + shortcuts",
        "cr_logical_verbal": "Logical verbal (assumption/strengthen-weaken) + 15 TC/SE",
        "awa_issue_essay": "Timed Issue essay",
        "milestone": "",
    },
    {
        "day": 9,
        "phase": "Data Analysis + Verbal Logic",
        "quant_review_focus": "Kaplan: Data Interpretation",
        "practice_timed_work": "Manhattan DI sets (timed)",
        "evaluate_focus": "Track DI timing + graph-reading mistakes",
        "cr_logical_verbal": "Princeton RC passage triage; 3 RC timed",
        "awa_issue_essay": "Outline + body paragraph drills",
        "milestone": "",
    },
    {
        "day": 10,
        "phase": "Data Analysis + Verbal Logic",
        "quant_review_focus": "Kaplan: Coordinate geometry + geometry basics",
        "practice_timed_work": "Manhattan geometry/coordinate mixed drills",
        "evaluate_focus": "Update formula sheet (slope, distance, area, angles)",
        "cr_logical_verbal": "Magoosh SE/TC clueing; 25 TC/SE timed",
        "awa_issue_essay": "Timed Issue essay (organization focus)",
        "milestone": "",
    },
    {
        "day": 11,
        "phase": "Data Analysis + Verbal Logic",
        "quant_review_focus": "Princeton Quant shortcuts (QC, estimation, plugging in)",
        "practice_timed_work": "Manhattan QC-heavy set + mixed arithmetic/algebra",
        "evaluate_focus": "Create QC trap list",
        "cr_logical_verbal": "ETS OG verbal set + explanation review",
        "awa_issue_essay": "Outline + rewrite intro/conclusion",
        "milestone": "",
    },
    {
        "day": 12,
        "phase": "Data Analysis + Verbal Logic",
        "quant_review_focus": "Weakness patch (Days 8–11 topics)",
        "practice_timed_work": "Sectional sim: 1 timed Quant + 1 timed Verbal section",
        "evaluate_focus": "Evaluate pacing + stamina + weak tags",
        "cr_logical_verbal": "Mixed logical verbal set (30–40 total)",
        "awa_issue_essay": "Timed Issue essay",
        "milestone": "",
    },
    {
        "day": 13,
        "phase": "Data Analysis + Verbal Logic",
        "quant_review_focus": "Official mock day",
        "practice_timed_work": "ETS PowerPrep 2 full-length timed",
        "evaluate_focus": "Score review: section accuracy, question types, timing",
        "cr_logical_verbal": "Light verbal only; save energy",
        "awa_issue_essay": "2 short outlines only",
        "milestone": "Mock 2 (official)",
    },
    {
        "day": 14,
        "phase": "Data Analysis + Verbal Logic",
        "quant_review_focus": "Deep review of Mock 2 + top weak quant topics",
        "practice_timed_work": "Redo all misses + Manhattan drills on top weak quant topics",
        "evaluate_focus": "Label every miss by root cause and topic",
        "cr_logical_verbal": "Princeton + Magoosh strategy fixes for mock mistakes",
        "awa_issue_essay": "Timed Issue essay + feedback review",
        "milestone": "",
    },
    {
        "day": 15,
        "phase": "Score Push",
        "quant_review_focus": "Targeted Quant repair: Weak Topic #1",
        "practice_timed_work": "Heavy Manhattan drill block (50–70 Q across day)",
        "evaluate_focus": "Accuracy tracking + rule capture",
        "cr_logical_verbal": "Short mixed verbal set (20 Q) on weakest verbal type",
        "awa_issue_essay": "Outline + example bank expansion",
        "milestone": "",
    },
    {
        "day": 16,
        "phase": "Score Push",
        "quant_review_focus": "Targeted Quant repair: Weak Topic #2",
        "practice_timed_work": "Timed mixed Quant sets (ETS OG + Manhattan)",
        "evaluate_focus": "Timing + skipping strategy review",
        "cr_logical_verbal": "CR-heavy day: argument/inference/strengthen/weaken",
        "awa_issue_essay": "Timed Issue essay",
        "milestone": "",
    },
    {
        "day": 17,
        "phase": "Score Push",
        "quant_review_focus": "Quant endurance day",
        "practice_timed_work": "Timed Quant section sim + extra DI/arithmetic",
        "evaluate_focus": "Analyze where time was lost",
        "cr_logical_verbal": "Timed Verbal section sim + review",
        "awa_issue_essay": "Outline only (recovery)",
        "milestone": "",
    },
    {
        "day": 18,
        "phase": "Score Push",
        "quant_review_focus": "Lighter Quant maintenance (20–30 mixed Q)",
        "practice_timed_work": "Light quant only; keep pace fresh",
        "evaluate_focus": "Focus on precision over volume",
        "cr_logical_verbal": "Heavy logical verbal + TC/SE maintenance",
        "awa_issue_essay": "AWA intensive: 2 timed Issue essays",
        "milestone": "",
    },
    {
        "day": 19,
        "phase": "Score Push",
        "quant_review_focus": "Quant refresh: Algebra + QC shortcuts",
        "practice_timed_work": "Manhattan algebra/QC mixed marathon",
        "evaluate_focus": "Redo hardest 15",
        "cr_logical_verbal": "ETS OG timed verbal set + explanation review",
        "awa_issue_essay": "Timed Issue essay (clarity first)",
        "milestone": "",
    },
    {
        "day": 20,
        "phase": "Score Push",
        "quant_review_focus": "Quant refresh: DI + Statistics",
        "practice_timed_work": "Timed DI sets (Manhattan + ETS OG)",
        "evaluate_focus": "Track graph-reading + unit mistakes",
        "cr_logical_verbal": "Long RC + logical verbal drills; passage mapping",
        "awa_issue_essay": "3 quick outlines (10 min each)",
        "milestone": "",
    },
    {
        "day": 21,
        "phase": "Score Push",
        "quant_review_focus": "Full weak-area recap + formula sheet",
        "practice_timed_work": "Mixed timed sets (1 Quant-style + 1 Verbal-style)",
        "evaluate_focus": "Review top 30 mistakes thoroughly",
        "cr_logical_verbal": "20 logical verbal Q on inference/assumption",
        "awa_issue_essay": "Timed Issue essay",
        "milestone": "Final pre-mock tune-up",
    },
    {
        "day": 22,
        "phase": "Final Mock + Taper",
        "quant_review_focus": "Final simulation (if possible)",
        "practice_timed_work": "PowerPrep Plus full-length official mock (optional)",
        "evaluate_focus": "Review score, pacing, stamina patterns",
        "cr_logical_verbal": "Very light verbal only",
        "awa_issue_essay": "Outline only (avoid fatigue)",
        "milestone": "Mock 3 optional (PP+)",
    },
    {
        "day": 23,
        "phase": "Final Mock + Taper",
        "quant_review_focus": "Full sim OR deep review day",
        "practice_timed_work": "If no PP+: full simulated GRE day; else targeted correction",
        "evaluate_focus": "Final correction pass on recurring errors",
        "cr_logical_verbal": "Final verbal miss review + vocab cleanup",
        "awa_issue_essay": "Timed Issue essay",
        "milestone": "",
    },
    {
        "day": 24,
        "phase": "Final Mock + Taper",
        "quant_review_focus": "Taper day: formulas + quant checklist",
        "practice_timed_work": "One short timed Quant set (15–20 Q), stop before fatigue",
        "evaluate_focus": "Review only; no heavy drilling",
        "cr_logical_verbal": "Short verbal mixed set + logical verbal refresher",
        "awa_issue_essay": "Final timed Issue essay + sample review",
        "milestone": "",
    },
    {
        "day": 25,
        "phase": "Final Mock + Taper",
        "quant_review_focus": "Confidence day: formulas/QC/DI review",
        "practice_timed_work": "8–10 easy/medium warm-up questions only",
        "evaluate_focus": "No heavy drilling; readiness check",
        "cr_logical_verbal": "Quick vocab flash review + 5–10 warm-up verbal Q",
        "awa_issue_essay": "1 outline only",
        "milestone": "Test-readiness day",
    },
]


def escape_ics_text(value: str) -> str:
    """Escape ICS text for SUMMARY / DESCRIPTION / LOCATION fields."""
    if value is None:
        return ""
    text = str(value)
    text = text.replace("\\", "\\\\")
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = text.replace("\n", "\\n")
    text = text.replace(";", r"\;")
    text = text.replace(",", r"\,")
    return text


def format_local_datetime(dt: datetime) -> str:
    """Format local (floating) datetime for ICS: YYYYMMDDTHHMMSS (no Z)."""
    return dt.strftime("%Y%m%dT%H%M%S")


def utc_dtstamp() -> str:
    """UTC DTSTAMP for ICS: YYYYMMDDTHHMMSSZ."""
    return datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")


def fold_ics_line(line: str, limit: int = 75) -> list[str]:
    """Fold long ICS lines using RFC-style continuation (CRLF + space)."""
    if len(line) <= limit:
        return [line]
    parts = []
    remaining = line
    while len(remaining) > limit:
        parts.append(remaining[:limit])
        remaining = " " + remaining[limit:]
    parts.append(remaining)
    return parts


def add_vevent(
    lines: list[str],
    *,
    summary: str,
    description: str,
    start_dt: datetime | None = None,
    end_dt: datetime | None = None,
    all_day_date: date | None = None,
) -> None:
    """Append a VEVENT to the ICS lines."""
    uid = str(uuid.uuid4())
    dtstamp = utc_dtstamp()

    event_lines = [
        "BEGIN:VEVENT",
        f"UID:{uid}",
        f"DTSTAMP:{dtstamp}",
        f"SUMMARY:{escape_ics_text(summary)}",
        f"DESCRIPTION:{escape_ics_text(description)}",
    ]

    if all_day_date is not None:
        next_day = all_day_date + timedelta(days=1)
        event_lines.append(f"DTSTART;VALUE=DATE:{all_day_date.strftime('%Y%m%d')}")
        event_lines.append(f"DTEND;VALUE=DATE:{next_day.strftime('%Y%m%d')}")
    else:
        if start_dt is None or end_dt is None:
            raise ValueError("Timed event requires start_dt and end_dt.")
        event_lines.append(f"DTSTART:{format_local_datetime(start_dt)}")
        event_lines.append(f"DTEND:{format_local_datetime(end_dt)}")

    event_lines.append("END:VEVENT")

    for line in event_lines:
        lines.extend(fold_ics_line(line))


def parse_date_yyyy_mm_dd(s: str) -> date:
    return datetime.strptime(s, "%Y-%m-%d").date()


def combine_date_time(d: date, hhmm: str) -> datetime:
    h, m = hhmm.split(":")
    return datetime.combine(d, time(hour=int(h), minute=int(m)))


def build_daily_timed_blocks(plan: dict, day_num: int) -> list[dict]:
    phase = plan.get("phase", "")
    quant = plan.get("quant_review_focus", "")
    practice = plan.get("practice_timed_work", "")
    evaluate = plan.get("evaluate_focus", "")
    cr = plan.get("cr_logical_verbal", "")
    awa = plan.get("awa_issue_essay", "")
    milestone = plan.get("milestone", "")

    # Study schedule + commute/misc constraints (added daily)
    blocks = [
        {
            "start": "05:30",
            "end": "06:00",
            "title": "Vocab Review",
            "desc": f"Spaced repetition (revise old + add new)\nPhase: {phase}",
        },
        {
            "start": "06:00",
            "end": "07:30",
            "title": "Review (Concept)",
            "desc": f"Kaplan Math / Magoosh / Princeton (topic learning)\nToday's focus: {quant}",
        },
        {
            "start": "07:45",
            "end": "10:15",
            "title": "Practice Block A",
            "desc": f"Manhattan 5lb topic drills or ETS OG authentic sets\nToday's practice: {practice}",
        },
        {
            "start": "09:00",
            "end": "10:00",
            "title": "Commute (AM)",
            "desc": "Commute to office",
        },
        {
            "start": "10:00",
            "end": "10:15",
            "title": "Misc / Buffer (AM)",
            "desc": "Setup, breakfast, admin, personal tasks",
        },
        {
            "start": "10:30",
            "end": "11:15",
            "title": "Evaluate A",
            "desc": f"Log misses in Mistake_Log, redo misses, note timing issues\nToday's evaluate focus: {evaluate}",
        },
        {
            "start": "11:15",
            "end": "13:00",
            "title": "Review (Strategy)",
            "desc": f"Princeton shortcuts + Magoosh concept refresh\nUse today's weaknesses and phase plan ({phase})",
        },
        {
            "start": "13:15",
            "end": "15:45",
            "title": "Practice Block B",
            "desc": f"Timed drills / mixed sets (Quant or Verbal)\nToday's practice: {practice}",
        },
        {
            "start": "16:00",
            "end": "16:45",
            "title": "Evaluate B",
            "desc": f"Error analysis + weak-topic tagging\nToday's evaluate focus: {evaluate}",
        },
        {
            "start": "16:00",
            "end": "17:00",
            "title": "Commute (PM)",
            "desc": "Commute back home",
        },
        {
            "start": "17:00",
            "end": "17:15",
            "title": "Misc / Buffer (PM)",
            "desc": "Reset, snack, short break",
        },
        {
            "start": "17:00",
            "end": "18:30",
            "title": "Mixed Timed Set",
            "desc": f"One timed section-style block for pacing\nMilestone context: {milestone or 'None'}",
        },
        {
            "start": "18:45",
            "end": "19:30",
            "title": "Review Mixed Set",
            "desc": f"Check misses + strategy fixes\nToday's evaluate focus: {evaluate}",
        },
        {
            "start": "19:30",
            "end": "20:30",
            "title": "AWA Issue Essay",
            "desc": f"grewritingprep.org timed essay / outline / feedback\nToday's AWA task: {awa}",
        },
        {
            "start": "20:45",
            "end": "21:45",
            "title": "CR / Logical Verbal",
            "desc": f"ETS OG + Princeton + Magoosh (argument/inference/RC logic)\nToday's verbal focus: {cr}",
        },
        {
            "start": "22:00",
            "end": "22:30",
            "title": "Vocab + Formula Recap",
            "desc": "Quick lock-in (words + quant formulas)\nReview today's weak tags and formula sheet",
        },
        {
            "start": "22:30",
            "end": "23:00",
            "title": "Plan Next Day",
            "desc": f"Set targets, prep books, sleep by 11:00 pm\nPrepare for Day {min(day_num + 1, 25)}",
        },
    ]

    return sorted(blocks, key=lambda b: (b["start"], b["end"], b["title"]))


def build_all_day_summary(plan: dict, day_num: int, day_date: date) -> tuple[str, str]:
    phase = plan.get("phase", "")
    quant = plan.get("quant_review_focus", "")
    practice = plan.get("practice_timed_work", "")
    evaluate = plan.get("evaluate_focus", "")
    cr = plan.get("cr_logical_verbal", "")
    awa = plan.get("awa_issue_essay", "")
    milestone = plan.get("milestone", "")

    summary = f"Day {day_num} — {phase}" if phase else f"Day {day_num}"
    description_lines = [
        f"Study Plan Day {day_num}",
        f"Date: {day_date.isoformat()}",
        f"Phase: {phase}",
        f"Quant / Review Focus: {quant}",
        f"Practice / Timed Work: {practice}",
        f"Evaluate Focus: {evaluate}",
        f"CR / Logical Verbal: {cr}",
        f"AWA (Issue Essay): {awa}",
        f"Milestone: {milestone or 'None'}",
    ]
    return summary, "\n".join(description_lines)


def main() -> None:
    if len(STUDY_PLAN_DAYS) != 25:
        raise ValueError(f"Expected 25 plan dictionaries, got {len(STUDY_PLAN_DAYS)}")

    # Normalize/sort by explicit day key (fallback to list position)
    normalized = []
    for idx, plan in enumerate(STUDY_PLAN_DAYS, start=1):
        p = dict(plan)
        p.setdefault("day", idx)
        normalized.append(p)
    normalized.sort(key=lambda x: int(x.get("day", 0)))

    # Validate day numbers are 1..25
    expected_days = list(range(1, 26))
    actual_days = [int(p["day"]) for p in normalized]
    if actual_days != expected_days:
        raise ValueError(f"Plan day numbers must be 1..25 in order. Got: {actual_days}")

    start_date_obj = parse_date_yyyy_mm_dd(START_DATE)

    lines: list[str] = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "PRODID:-//OpenAI//GRE Study Plan ICS Generator//EN",
        "CALSCALE:GREGORIAN",
        "METHOD:PUBLISH",
        "X-WR-CALNAME:25-Day Study Plan",
    ]

    for offset in range(25):
        day_date = start_date_obj + timedelta(days=offset)
        plan = normalized[offset]
        day_num = offset + 1

        # All-day summary event
        summary, description = build_all_day_summary(plan, day_num, day_date)
        add_vevent(
            lines,
            summary=summary,
            description=description,
            all_day_date=day_date,
        )

        # Timed events
        for block in build_daily_timed_blocks(plan, day_num):
            start_dt = combine_date_time(day_date, block["start"])
            end_dt = combine_date_time(day_date, block["end"])
            add_vevent(
                lines,
                summary=f"Day {day_num} — {block['title']}",
                description=block["desc"],
                start_dt=start_dt,
                end_dt=end_dt,
            )

    lines.append("END:VCALENDAR")

    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as f:
        f.write("\r\n".join(lines) + "\r\n")

    print(f"Wrote {OUTPUT_FILE} starting from {START_DATE}")


if __name__ == "__main__":
    main()