from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
from openpyxl.worksheet.table import Table, TableStyleInfo


# =========================
# Shared styling helpers
# =========================
HEADER_FILL = PatternFill("solid", fgColor="1F4E79")
HEADER_FONT = Font(color="FFFFFF", bold=True)
SUBHEADER_FILL = PatternFill("solid", fgColor="D9E1F2")
CENTER = Alignment(vertical="center", horizontal="center", wrap_text=True)
LEFT_WRAP = Alignment(vertical="top", horizontal="left", wrap_text=True)
THIN_GRAY = Border(
    left=Side(style="thin", color="D9D9D9"),
    right=Side(style="thin", color="D9D9D9"),
    top=Side(style="thin", color="D9D9D9"),
    bottom=Side(style="thin", color="D9D9D9"),
)

DATE_FMT = "yyyy-mm-dd"


def add_headers(ws, columns):
    """columns = [(name, width), ...]"""
    for i, (name, width) in enumerate(columns, start=1):
        c = ws.cell(row=1, column=i, value=name)
        c.fill = HEADER_FILL
        c.font = HEADER_FONT
        c.alignment = CENTER
        c.border = THIN_GRAY
        ws.column_dimensions[get_column_letter(i)].width = width
    ws.row_dimensions[1].height = 30
    ws.freeze_panes = "A2"


def add_table(ws, ref, name, style="TableStyleMedium2"):
    tab = Table(displayName=name, ref=ref)
    tab.tableStyleInfo = TableStyleInfo(
        name=style, showRowStripes=True, showColumnStripes=False
    )
    ws.add_table(tab)


def style_data_range(ws, start_row, end_row, ncols):
    for r in range(start_row, end_row + 1):
        for c in range(1, ncols + 1):
            cell = ws.cell(r, c)
            cell.alignment = LEFT_WRAP
            cell.border = THIN_GRAY


def make_lists_header(ws, headers):
    for cidx, h in enumerate(headers, start=1):
        c = ws.cell(row=1, column=cidx, value=h)
        c.font = Font(bold=True)
        c.fill = SUBHEADER_FILL
        c.alignment = CENTER
        c.border = THIN_GRAY


def write_list_col(ws, col, values, start_row=2):
    for i, v in enumerate(values, start=start_row):
        ws.cell(row=i, column=col, value=v)


def add_list_validation(ws, col_idx, formula1, max_row):
    dv = DataValidation(type="list", formula1=formula1, allow_blank=True)
    ws.add_data_validation(dv)
    col_letter = get_column_letter(col_idx)
    dv.add(f"{col_letter}2:{col_letter}{max_row}")
    return dv


# ==========================================
# Unified dropdown lists
# ==========================================
def build_lists_sheet(wb):
    ws = wb.create_sheet("Lists")

    headers = [
        "PlanStatus",  # A
        "Phase",  # B
        "Source",  # C
        "Section",  # D
        "ErrorType",  # E
        "TimedYN",  # F
        "FixStatus",  # G
        "VocabMastery",  # H
        "YesNo",  # I
        "QuantTopic",  # J
        "VerbalType",  # K
        "TimingIssue",  # L
        "Difficulty",  # M
        "Outcome",  # N
        "AWARating",  # O
    ]
    make_lists_header(ws, headers)

    plan_status = ["Not started", "In progress", "Completed", "Partial", "Skipped"]
    phases = [
        "Foundation + Diagnostic",
        "Data Analysis + Verbal Logic",
        "Score Push",
        "Final Mock + Taper",
    ]
    sources = [
        "ETS PowerPrep",
        "ETS PowerPrep Plus",
        "ETS Official Guide (OG)",
        "Kaplan GRE Math Workbook",
        "Manhattan 5lb",
        "Magoosh YouTube",
        "Princeton Review Premium GRE",
        "grewritingprep.org",
        "Personal notes",
        "Other",
    ]
    sections = ["Quant", "Verbal", "AWA", "Mixed"]
    error_types = [
        "Concept gap",
        "Careless error",
        "Time pressure",
        "Misread question",
        "Strategy gap",
    ]
    timed_yn = ["No", "Yes"]
    fix_status = ["Open", "Revisit", "Fixed"]
    vocab_mastery = [0, 1, 2, 3]
    yesno = ["No", "Yes"]
    quant_topics = [
        "Arithmetic",
        "Number Properties",
        "Fractions/Decimals/Percent",
        "Ratios/Averages",
        "Algebra",
        "Inequalities",
        "Exponents/Roots",
        "Quadratics",
        "Word Problems",
        "Data Interpretation",
        "Statistics",
        "Geometry",
        "Coordinate Geometry",
        "Quant Comparison",
        "Other Quant",
    ]
    verbal_types = [
        "TC",
        "SE",
        "RC Main Idea",
        "RC Inference",
        "RC Detail",
        "RC Argument",
        "Critical Reasoning",
        "Sentence Logic",
        "Logical Verbal",
        "AWA Issue",
        "Other Verbal",
    ]
    timing_issues = [
        "None",
        "Spent too long",
        "Rushed",
        "Skipped too late",
        "Slow setup",
        "Slow reading",
        "Graph reading delay",
        "Double-checking too much",
    ]
    difficulty = ["Easy", "Medium", "Hard", "Unknown"]
    outcomes = ["Wrong", "Guessed", "Slow Correct"]
    awa_ratings = [1, 2, 3, 4, 5]

    all_cols = [
        plan_status,
        phases,
        sources,
        sections,
        error_types,
        timed_yn,
        fix_status,
        vocab_mastery,
        yesno,
        quant_topics,
        verbal_types,
        timing_issues,
        difficulty,
        outcomes,
        awa_ratings,
    ]

    for col, vals in enumerate(all_cols, start=1):
        write_list_col(ws, col, vals)

    for c in range(1, 16):
        ws.column_dimensions[get_column_letter(c)].width = 24

    ws["Q1"] = "Classification help"
    ws["Q1"].font = Font(bold=True)
    ws["Q1"].fill = SUBHEADER_FILL
    ws["Q2"] = "Concept gap = didn't know concept/approach"
    ws["Q3"] = "Careless = knew it, execution mistake"
    ws["Q4"] = "Time pressure = pacing problem"
    ws["Q5"] = "Misread = stem/graph/keyword mistake"
    ws["Q6"] = "Strategy gap = knew concept, used poor method"
    ws["Q7"] = "Use Quant Topic OR Verbal Type (leave the other blank)"
    ws.column_dimensions["Q"].width = 54


# ==========================================
# Home sheet
# ==========================================
def build_home_sheet(wb):
    ws = wb.active
    ws.title = "Home"

    ws["A1"] = "GRE Master Tracker (Fulbright Pakistan 25-Day Plan)"
    ws["A1"].font = Font(bold=True, size=14, color="FFFFFF")
    ws["A1"].fill = HEADER_FILL
    ws.merge_cells("A1:E1")
    ws.row_dimensions[1].height = 26

    for col, width in {"A": 24, "B": 52, "C": 20, "D": 16, "E": 34}.items():
        ws.column_dimensions[col].width = width

    headers = ["Sheet", "Purpose", "When to use", "Priority", "Notes"]
    for i, h in enumerate(headers, start=1):
        c = ws.cell(row=3, column=i, value=h)
        c.fill = SUBHEADER_FILL
        c.font = Font(bold=True)
        c.alignment = CENTER
        c.border = THIN_GRAY

    rows = [
        [
            "Daily_Template",
            "Daily schedule template (Review → Practice → Evaluate)",
            "Daily",
            "High",
            "Use as your routine",
        ],
        [
            "Resource_Map",
            "Resource-to-task mapping (Kaplan, Manhattan, ETS, etc.)",
            "As needed",
            "Medium",
            "Use for planning",
        ],
        [
            "Plan",
            "25-day syllabus + progress tracker",
            "Daily",
            "High",
            "Main study command center",
        ],
        [
            "Mistake_Log",
            "Unified error + miss log (wrong/guess/slow-correct)",
            "After practice",
            "High",
            "Most important sheet",
        ],
        [
            "Vocab",
            "Spaced repetition vocab tracker",
            "Morning + Night",
            "High",
            "Use every day",
        ],
        [
            "Daily_Checklist",
            "Nightly 5–10 min evaluation checklist",
            "Nightly",
            "High",
            "Keep this habit",
        ],
        [
            "Dashboard",
            "Combined prep + evaluation dashboard",
            "Every 2–3 days",
            "Medium",
            "Auto-updates",
        ],
        [
            "Lists",
            "Dropdown values (hidden)",
            "Rarely",
            "Low",
            "Do not edit unless needed",
        ],
    ]
    for r, row in enumerate(rows, start=4):
        for cidx, val in enumerate(row, start=1):
            cell = ws.cell(row=r, column=cidx, value=val)
            cell.alignment = LEFT_WRAP
            cell.border = THIN_GRAY

    ws["A14"] = "Plan Principles"
    ws["A14"].font = Font(bold=True)
    ws["A14"].fill = SUBHEADER_FILL
    principles = [
        "• Daily cycle: Review → Practice → Evaluate",
        "• High-ROI focus: Arithmetic, Algebra, DI, Vocab, RC/CR logic",
        "• AWA: Daily Issue Essay work (grewritingprep.org)",
        "• Mocks: 2 ETS PowerPrep + optional PowerPrep Plus",
    ]
    for i, txt in enumerate(principles, start=15):
        ws[f"A{i}"] = txt
        ws[f"A{i}"].border = THIN_GRAY
        ws[f"A{i}"].alignment = LEFT_WRAP

    ws["C14"] = "Recommended daily workflow"
    ws["C14"].font = Font(bold=True)
    ws["C14"].fill = SUBHEADER_FILL
    workflow = [
        "1) Check Daily_Template + Plan",
        "2) Study and practice",
        "3) Log mistakes in Mistake_Log",
        "4) Update Vocab",
        "5) Fill Daily_Checklist",
    ]
    for i, txt in enumerate(workflow, start=15):
        ws[f"C{i}"] = txt
        ws[f"C{i}"].border = THIN_GRAY
        ws[f"C{i}"].alignment = LEFT_WRAP


# ==========================================
# Daily time template sheet
# ==========================================
def build_daily_template_sheet(wb):
    ws = wb.create_sheet("Daily_Template")

    cols = [
        ("Time", 14),
        ("Block", 28),
        ("Purpose / Resource", 64),
        ("Done?", 10),
        ("Notes", 34),
    ]
    add_headers(ws, cols)

    rows = [
        (
            "5:30–6:00",
            "Vocab Review",
            "Spaced repetition (revise old + add new)",
            "",
            "",
        ),
        (
            "6:00–7:30",
            "Review (Concept)",
            "Kaplan Math / Magoosh / Princeton (topic learning)",
            "",
            "",
        ),
        (
            "7:45–10:15",
            "Practice Block A",
            "Manhattan 5lb topic drills or ETS OG authentic sets",
            "",
            "",
        ),
        (
            "10:30–11:15",
            "Evaluate A",
            "Log misses in Mistake_Log, redo misses, note timing issues",
            "",
            "",
        ),
        (
            "11:15–1:00",
            "Review (Strategy)",
            "Princeton shortcuts + Magoosh concept refresh",
            "",
            "",
        ),
        (
            "1:15–3:45",
            "Practice Block B",
            "Timed drills / mixed sets (Quant or Verbal)",
            "",
            "",
        ),
        ("4:00–4:45", "Evaluate B", "Error analysis + weak-topic tagging", "", ""),
        (
            "5:00–6:30",
            "Mixed Timed Set",
            "One timed section-style block for pacing",
            "",
            "",
        ),
        ("6:45–7:30", "Review Mixed Set", "Check misses + strategy fixes", "", ""),
        (
            "7:30–8:30",
            "AWA Issue Essay",
            "grewritingprep.org timed essay / outline / feedback",
            "",
            "",
        ),
        (
            "8:45–9:45",
            "CR / Logical Verbal",
            "ETS OG + Princeton + Magoosh (argument/inference/RC logic)",
            "",
            "",
        ),
        (
            "10:00–10:30",
            "Vocab + Formula Recap",
            "Quick lock-in (words + quant formulas)",
            "",
            "",
        ),
        (
            "10:30–11:00",
            "Plan Next Day",
            "Set targets, prep books, sleep by 11:00 pm",
            "",
            "",
        ),
    ]

    max_row = 120
    for r, row in enumerate(rows, start=2):
        for c, val in enumerate(row, start=1):
            ws.cell(r, c, val)

    style_data_range(ws, 2, max_row, len(cols))
    add_table(ws, f"A1:E{max_row}", "tblDailyTemplate")
    add_list_validation(ws, 4, "=Lists!$I$2:$I$10", max_row)


# ==========================================
# Resource mapping sheet
# ==========================================
def build_resource_map_sheet(wb):
    ws = wb.create_sheet("Resource_Map")

    cols = [
        ("Resource", 30),
        ("Primary Role", 34),
        ("Best Use", 40),
        ("Notes", 42),
    ]
    add_headers(ws, cols)

    rows = [
        (
            "Kaplan GRE Math Workbook",
            "Concept refresh",
            "Arithmetic, Algebra, DI, fundamentals",
            "Use in Review blocks",
        ),
        (
            "Manhattan 5lb",
            "Heavy drilling",
            "Quant volume + timed mixed sets",
            "Use after concept review",
        ),
        (
            "Magoosh YouTube",
            "Fast clarity + verbal strategy",
            "TC/SE, RC, CR logic, weak-topic repair",
            "Great for patch days",
        ),
        (
            "Princeton Review Premium GRE",
            "Shortcuts + pacing",
            "QC, plugging in, backsolving, elimination",
            "Best in strategy blocks",
        ),
        (
            "ETS Official Guide (OG)",
            "Authentic practice",
            "Verbal/Quant wording + answer logic",
            "Very high ROI",
        ),
        (
            "ETS PowerPrep",
            "Official full mocks",
            "Diagnostics + timing behavior",
            "Use strict timing",
        ),
        (
            "ETS PowerPrep Plus",
            "Optional final official mock",
            "Final simulation before test",
            "Use if available",
        ),
        (
            "grewritingprep.org",
            "AWA Issue Essay",
            "Timed essays, outlines, feedback",
            "Use daily",
        ),
        (
            "Personal notes",
            "Memory reinforcement",
            "Fix/rule recap + formula review",
            "Review nightly",
        ),
    ]

    max_row = 60
    for r, row in enumerate(rows, start=2):
        for c, val in enumerate(row, start=1):
            ws.cell(r, c, val)

    style_data_range(ws, 2, max_row, len(cols))
    add_table(ws, f"A1:D{max_row}", "tblResourceMap")


# ==========================================
# 25-day Plan sheet
# ==========================================
def build_plan_sheet(wb):
    ws = wb.create_sheet("Plan")

    plan_cols = [
        ("Day", 6),  # A
        ("Phase", 26),  # B
        ("Quant / Review Focus", 34),  # C
        ("Practice / Timed Work", 42),  # D
        ("Evaluate Focus", 34),  # E
        ("CR / Logical Verbal", 40),  # F
        ("AWA (Issue Essay)", 32),  # G
        ("Milestone", 28),  # H
        ("Status", 14),  # I
        ("Completion %", 12),  # J
        ("Hours Planned", 12),  # K
        ("Hours Done", 11),  # L
        ("Quant Accuracy %", 14),  # M
        ("Verbal Accuracy %", 14),  # N
        ("AWA Done?", 10),  # O
        ("Notes", 30),  # P
    ]
    add_headers(ws, plan_cols)

    prep_rows = [
        (
            1,
            "Foundation + Diagnostic",
            "Diagnostic day",
            "ETS PowerPrep 1 full-length mock (strict timing)",
            "Review every miss; identify weak topics/types; start Mistake_Log",
            "Light verbal review only; note weak RC/TC/SE/CR patterns",
            "Outline only on grewritingprep.org",
            "Mock 1 (official diagnostic)",
            10,
        ),
        (
            2,
            "Foundation + Diagnostic",
            "Kaplan: Number Properties",
            "Manhattan 5lb number properties / integer drills",
            "Redo misses untimed; write one-line lessons",
            "Princeton verbal overview + Magoosh vocab strategy; 20 TC/SE",
            "Timed 30-min Issue essay",
            "",
            10,
        ),
        (
            3,
            "Foundation + Diagnostic",
            "Kaplan: Fractions / Decimals / Percent",
            "Manhattan fractions/ratios/percent drills",
            "Formula recap + classify mistakes (concept/setup/arithmetic)",
            "Magoosh TC/SE strategy; 25 TC/SE + 10 logical verbal",
            "Outline + intro/body practice",
            "",
            10,
        ),
        (
            4,
            "Foundation + Diagnostic",
            "Kaplan: Ratios / Averages / % change",
            "Manhattan word problems on these topics",
            "Build quick percent/ratio formula sheet",
            "Princeton RC shortcuts; 2 short RC + 15 TC/SE",
            "Timed Issue essay (thesis + examples)",
            "",
            10,
        ),
        (
            5,
            "Foundation + Diagnostic",
            "Kaplan: Algebra foundations",
            "Manhattan algebra drills",
            "Log algebra miss patterns (translation/sign/manipulation)",
            "Magoosh RC main idea/inference; 2 RC sets + 10 logical verbal",
            "3 quick outlines (10 min each)",
            "",
            10,
        ),
        (
            6,
            "Foundation + Diagnostic",
            "Kaplan: Inequalities / Exponents / Roots",
            "Manhattan inequalities/exponents practice",
            "Redo hardest 15; note traps",
            "20 TC/SE + 1 long RC passage; vocab update",
            "Timed Issue essay + self-review",
            "",
            10,
        ),
        (
            7,
            "Foundation + Diagnostic",
            "Kaplan: Quadratics + translating words",
            "Manhattan mixed algebra timed set",
            "Weekly Quant review: revisit all misses from Days 2–6",
            "ETS OG small verbal set; review explanations",
            "1 outline + build example bank",
            "Weekly audit #1",
            10,
        ),
        (
            8,
            "Data Analysis + Verbal Logic",
            "Kaplan: Statistics + data tables",
            "Manhattan stats/data-analysis drills",
            "Make stats cheat-sheet + shortcuts",
            "Logical verbal (assumption/strengthen-weaken) + 15 TC/SE",
            "Timed Issue essay",
            "",
            10,
        ),
        (
            9,
            "Data Analysis + Verbal Logic",
            "Kaplan: Data Interpretation",
            "Manhattan DI sets (timed)",
            "Track DI timing + graph-reading mistakes",
            "Princeton RC passage triage; 3 RC timed",
            "Outline + body paragraph drills",
            "",
            10,
        ),
        (
            10,
            "Data Analysis + Verbal Logic",
            "Kaplan: Coordinate geometry + geometry basics",
            "Manhattan geometry/coordinate mixed drills",
            "Update formula sheet (slope, distance, area, angles)",
            "Magoosh SE/TC clueing; 25 TC/SE timed",
            "Timed Issue essay (organization focus)",
            "",
            10,
        ),
        (
            11,
            "Data Analysis + Verbal Logic",
            "Princeton Quant shortcuts (QC, estimation, plugging in)",
            "Manhattan QC-heavy set + mixed arithmetic/algebra",
            "Create QC trap list",
            "ETS OG verbal set + explanation review",
            "Outline + rewrite intro/conclusion",
            "",
            10,
        ),
        (
            12,
            "Data Analysis + Verbal Logic",
            "Weakness patch (Days 8–11 topics)",
            "Sectional sim: 1 timed Quant + 1 timed Verbal section",
            "Evaluate pacing + stamina + weak tags",
            "Mixed logical verbal set (30–40 total)",
            "Timed Issue essay",
            "",
            10,
        ),
        (
            13,
            "Data Analysis + Verbal Logic",
            "Official mock day",
            "ETS PowerPrep 2 full-length timed",
            "Score review: section accuracy, question types, timing",
            "Light verbal only; save energy",
            "2 short outlines only",
            "Mock 2 (official)",
            10,
        ),
        (
            14,
            "Data Analysis + Verbal Logic",
            "Deep review of Mock 2 + top weak quant topics",
            "Redo all misses + Manhattan drills on top weak quant topics",
            "Label every miss by root cause and topic",
            "Princeton + Magoosh strategy fixes for mock mistakes",
            "Timed Issue essay + feedback review",
            "",
            10,
        ),
        (
            15,
            "Score Push",
            "Targeted Quant repair: Weak Topic #1",
            "Heavy Manhattan drill block (50–70 Q across day)",
            "Accuracy tracking + rule capture",
            "Short mixed verbal set (20 Q) on weakest verbal type",
            "Outline + example bank expansion",
            "",
            10,
        ),
        (
            16,
            "Score Push",
            "Targeted Quant repair: Weak Topic #2",
            "Timed mixed Quant sets (ETS OG + Manhattan)",
            "Timing + skipping strategy review",
            "CR-heavy day: argument/inference/strengthen/weaken",
            "Timed Issue essay",
            "",
            10,
        ),
        (
            17,
            "Score Push",
            "Quant endurance day",
            "Timed Quant section sim + extra DI/arithmetic",
            "Analyze where time was lost",
            "Timed Verbal section sim + review",
            "Outline only (recovery)",
            "",
            10,
        ),
        (
            18,
            "Score Push",
            "Lighter Quant maintenance (20–30 mixed Q)",
            "Light quant only; keep pace fresh",
            "Focus on precision over volume",
            "Heavy logical verbal + TC/SE maintenance",
            "AWA intensive: 2 timed Issue essays",
            "",
            10,
        ),
        (
            19,
            "Score Push",
            "Quant refresh: Algebra + QC shortcuts",
            "Manhattan algebra/QC mixed marathon",
            "Redo hardest 15",
            "ETS OG timed verbal set + explanation review",
            "Timed Issue essay (clarity first)",
            "",
            10,
        ),
        (
            20,
            "Score Push",
            "Quant refresh: DI + Statistics",
            "Timed DI sets (Manhattan + ETS OG)",
            "Track graph-reading + unit mistakes",
            "Long RC + logical verbal drills; passage mapping",
            "3 quick outlines (10 min each)",
            "",
            10,
        ),
        (
            21,
            "Score Push",
            "Full weak-area recap + formula sheet",
            "Mixed timed sets (1 Quant-style + 1 Verbal-style)",
            "Review top 30 mistakes thoroughly",
            "20 logical verbal Q on inference/assumption",
            "Timed Issue essay",
            "Final pre-mock tune-up",
            10,
        ),
        (
            22,
            "Final Mock + Taper",
            "Final simulation (if possible)",
            "PowerPrep Plus full-length official mock (optional)",
            "Review score, pacing, stamina patterns",
            "Very light verbal only",
            "Outline only (avoid fatigue)",
            "Mock 3 optional (PP+)",
            10,
        ),
        (
            23,
            "Final Mock + Taper",
            "Full sim OR deep review day",
            "If no PP+: full simulated GRE day; else targeted correction",
            "Final correction pass on recurring errors",
            "Final verbal miss review + vocab cleanup",
            "Timed Issue essay",
            "",
            10,
        ),
        (
            24,
            "Final Mock + Taper",
            "Taper day: formulas + quant checklist",
            "One short timed Quant set (15–20 Q), stop before fatigue",
            "Review only; no heavy drilling",
            "Short verbal mixed set + logical verbal refresher",
            "Final timed Issue essay + sample review",
            "",
            8,
        ),
        (
            25,
            "Final Mock + Taper",
            "Confidence day: formulas/QC/DI review",
            "8–10 easy/medium warm-up questions only",
            "No heavy drilling; readiness check",
            "Quick vocab flash review + 5–10 warm-up verbal Q",
            "1 outline only",
            "Test-readiness day",
            6,
        ),
    ]

    max_row = 400
    for idx, row in enumerate(prep_rows, start=2):
        day, phase, q_review, practice, eval_focus, cr, awa, milestone, hrs_planned = (
            row
        )
        ws.cell(idx, 1, day)
        ws.cell(idx, 2, phase)
        ws.cell(idx, 3, q_review)
        ws.cell(idx, 4, practice)
        ws.cell(idx, 5, eval_focus)
        ws.cell(idx, 6, cr)
        ws.cell(idx, 7, awa)
        ws.cell(idx, 8, milestone)
        ws.cell(idx, 9, "Not started")
        ws.cell(
            idx,
            10,
            f'=IF(I{idx}="Completed",1,IF(I{idx}="Partial",0.5,IF(I{idx}="In progress",0.25,0)))',
        )
        ws.cell(idx, 11, hrs_planned)
        ws.cell(idx, 12, "")
        ws.cell(idx, 13, "")
        ws.cell(idx, 14, "")
        ws.cell(idx, 15, "")
        ws.cell(idx, 16, "")

    for r in range(2, max_row + 1):
        ws.cell(r, 10).number_format = "0%"
        ws.cell(r, 13).number_format = "0%"
        ws.cell(r, 14).number_format = "0%"

    style_data_range(ws, 2, max_row, len(plan_cols))
    add_table(ws, f"A1:{get_column_letter(len(plan_cols))}{max_row}", "tblPlan")

    add_list_validation(ws, 2, "=Lists!$B$2:$B$20", max_row)  # Phase
    add_list_validation(ws, 9, "=Lists!$A$2:$A$20", max_row)  # Plan status
    add_list_validation(ws, 15, "=Lists!$I$2:$I$10", max_row)  # AWA Done? yes/no

    rng = f"A2:{get_column_letter(len(plan_cols))}{max_row}"
    ws.conditional_formatting.add(
        rng,
        FormulaRule(
            formula=['$I2="Completed"'], fill=PatternFill("solid", fgColor="C6E0B4")
        ),
    )
    ws.conditional_formatting.add(
        rng,
        FormulaRule(
            formula=['$I2="Partial"'], fill=PatternFill("solid", fgColor="FFF2CC")
        ),
    )
    ws.conditional_formatting.add(
        rng,
        FormulaRule(
            formula=['$I2="Skipped"'], fill=PatternFill("solid", fgColor="F8CBAD")
        ),
    )

    note_col = get_column_letter(len(plan_cols) + 2)
    ws[f"{note_col}1"] = "How to use Plan"
    ws[f"{note_col}1"].font = Font(bold=True)
    ws[f"{note_col}1"].fill = SUBHEADER_FILL
    notes = [
        "Mark Status daily (Not started / In progress / Completed / Partial / Skipped).",
        "Enter Hours Done + Quant/Verbal Accuracy after your study day.",
        "Mark AWA Done? = Yes if you completed essay or outlines.",
        "Use Notes for next-day fixes and reminders.",
    ]
    for i, txt in enumerate(notes, start=2):
        ws[f"{note_col}{i}"] = txt
        ws[f"{note_col}{i}"].alignment = LEFT_WRAP
    ws.column_dimensions[note_col].width = 58


# ==========================================
# Unified Mistake Log
# ==========================================
def build_mistake_log_sheet(wb):
    ws = wb.create_sheet("Mistake_Log")

    cols = [
        ("Date", 12),  # A
        ("Study Day", 9),  # B
        ("Source", 22),  # C
        ("Session / Book / Test", 22),  # D
        ("Section", 10),  # E
        ("Question ID", 12),  # F
        ("Quant Topic", 18),  # G
        ("Verbal Type", 18),  # H
        ("Difficulty", 10),  # I
        ("Timed?", 8),  # J
        ("Outcome", 14),  # K
        ("Error Type", 16),  # L
        ("Timing Issue", 18),  # M
        ("Time Spent (sec)", 14),  # N
        ("Target (sec)", 12),  # O
        ("Why I Missed", 32),  # P
        ("Fix / Rule Learned", 32),  # Q
        ("Revisit Date", 12),  # R
        ("Retried?", 10),  # S
        ("Status", 12),  # T
        ("Notes", 24),  # U
    ]
    add_headers(ws, cols)
    max_row = 3000

    for r in range(2, max_row + 1):
        ws.cell(r, 1).number_format = DATE_FMT
        ws.cell(r, 18).number_format = DATE_FMT

        # Auto target time by section
        ws.cell(
            r, 15, f'=IF(E{r}="","",IF(E{r}="Quant",105,IF(E{r}="Verbal",90,1800)))'
        )

        # Auto revisit date suggestion by error type
        ws.cell(
            r,
            18,
            f'=IF(A{r}="","",IF(L{r}="Careless error",A{r}+1,IF(L{r}="Time pressure",A{r}+2,IF(L{r}="Misread question",A{r}+2,IF(L{r}="Strategy gap",A{r}+3,A{r}+4)))))',
        )

    style_data_range(ws, 2, max_row, len(cols))
    add_table(ws, f"A1:{get_column_letter(len(cols))}{max_row}", "tblMistakeLog")

    # Validations
    add_list_validation(ws, 3, "=Lists!$C$2:$C$30", max_row)  # Source
    add_list_validation(ws, 5, "=Lists!$D$2:$D$10", max_row)  # Section
    add_list_validation(ws, 7, "=Lists!$J$2:$J$40", max_row)  # Quant topic
    add_list_validation(ws, 8, "=Lists!$K$2:$K$40", max_row)  # Verbal type
    add_list_validation(ws, 9, "=Lists!$M$2:$M$10", max_row)  # Difficulty
    add_list_validation(ws, 10, "=Lists!$F$2:$F$10", max_row)  # Timed?
    add_list_validation(ws, 11, "=Lists!$N$2:$N$20", max_row)  # Outcome
    add_list_validation(ws, 12, "=Lists!$E$2:$E$20", max_row)  # Error type
    add_list_validation(ws, 13, "=Lists!$L$2:$L$20", max_row)  # Timing issue
    add_list_validation(ws, 19, "=Lists!$I$2:$I$10", max_row)  # Retried?
    add_list_validation(ws, 20, "=Lists!$G$2:$G$20", max_row)  # Fix status

    # Conditional formatting
    data_rng = f"A2:{get_column_letter(len(cols))}{max_row}"
    ws.conditional_formatting.add(
        data_rng,
        FormulaRule(
            formula=['$T2="Fixed"'], fill=PatternFill("solid", fgColor="D9EAD3")
        ),
    )
    ws.conditional_formatting.add(
        data_rng,
        FormulaRule(
            formula=['$L2="Concept gap"'], fill=PatternFill("solid", fgColor="FDE9D9")
        ),
    )
    ws.conditional_formatting.add(
        data_rng,
        FormulaRule(
            formula=['$L2="Careless error"'],
            fill=PatternFill("solid", fgColor="FFF2CC"),
        ),
    )
    ws.conditional_formatting.add(
        data_rng,
        FormulaRule(
            formula=['$L2="Time pressure"'], fill=PatternFill("solid", fgColor="E7E6E6")
        ),
    )
    ws.conditional_formatting.add(
        f"R2:R{max_row}",
        FormulaRule(
            formula=['AND($R2<>"",$R2<TODAY(),$T2<>"Fixed")'],
            fill=PatternFill("solid", fgColor="F4CCCC"),
        ),
    )
    ws.conditional_formatting.add(
        f"N2:N{max_row}",
        FormulaRule(
            formula=['AND($N2<>"",$O2<>"",$N2>$O2)'],
            fill=PatternFill("solid", fgColor="FFE699"),
        ),
    )

    how_col = get_column_letter(len(cols) + 2)
    ws[f"{how_col}1"] = "How to use Mistake_Log"
    ws[f"{how_col}1"].font = Font(bold=True)
    ws[f"{how_col}1"].fill = SUBHEADER_FILL
    notes = [
        "Log wrong questions, guesses, and slow-corrects in one sheet.",
        "Use Quant Topic OR Verbal Type (leave the other blank).",
        "Error Type = root cause (concept/careless/time/etc).",
        "Status should move Open → Revisit → Fixed.",
        "Keep 'Fix / Rule Learned' short and specific.",
    ]
    for i, txt in enumerate(notes, start=2):
        ws[f"{how_col}{i}"] = txt
        ws[f"{how_col}{i}"].alignment = LEFT_WRAP
    ws.column_dimensions[how_col].width = 54


# ==========================================
# Vocab sheet
# ==========================================
def build_vocab_sheet(wb):
    ws = wb.create_sheet("Vocab")

    cols = [
        ("Date Added", 12),
        ("Word", 20),
        ("Meaning", 28),
        ("Synonym / Trigger", 20),
        ("Example", 34),
        ("Source", 22),
        ("Mastery (0-3)", 12),
        ("Last Reviewed", 12),
        ("Next Review", 12),
        ("Reviewed Today?", 12),
        ("Tag (TC/SE/RC/etc.)", 18),
        ("Notes", 24),
    ]
    add_headers(ws, cols)
    max_row = 2000

    for r in range(2, max_row + 1):
        ws.cell(r, 1).number_format = DATE_FMT
        ws.cell(r, 8).number_format = DATE_FMT
        ws.cell(r, 9).number_format = DATE_FMT
        ws.cell(r, 9, f'=IF(H{r}="","",H{r}+IF(G{r}=0,1,IF(G{r}=1,2,IF(G{r}=2,4,7))))')

    style_data_range(ws, 2, max_row, len(cols))
    add_table(ws, f"A1:{get_column_letter(len(cols))}{max_row}", "tblVocab")

    add_list_validation(ws, 6, "=Lists!$C$2:$C$30", max_row)  # Source
    add_list_validation(ws, 7, "=Lists!$H$2:$H$10", max_row)  # Mastery
    add_list_validation(ws, 10, "=Lists!$I$2:$I$10", max_row)  # Reviewed Today?
    add_list_validation(ws, 11, "=Lists!$K$2:$K$40", max_row)  # Verbal tag

    ws.conditional_formatting.add(
        f"A2:{get_column_letter(len(cols))}{max_row}",
        FormulaRule(
            formula=['AND($I2<>"",$I2<=TODAY(),$J2<>"Yes")'],
            fill=PatternFill("solid", fgColor="FCE4D6"),
        ),
    )


# ==========================================
# Daily checklist sheet (nightly evaluation)
# ==========================================
def build_daily_checklist_sheet(wb):
    ws = wb.create_sheet("Daily_Checklist")

    cols = [
        ("Date", 12),  # A
        ("Study Day", 9),  # B
        ("Quant Accuracy %", 14),  # C
        ("TC/SE Accuracy %", 14),  # D
        ("RC Accuracy %", 12),  # E
        ("Logical Verbal %", 14),  # F
        ("Verbal Avg %", 12),  # G
        ("Timing Issue (where?)", 22),  # H
        ("Careless Errors Count", 18),  # I
        ("New Vocab", 10),  # J
        ("Vocab Reviewed", 13),  # K
        ("AWA Clarity (1-5)", 14),  # L
        ("AWA Structure (1-5)", 16),  # M
        ("AWA Examples (1-5)", 15),  # N
        ("AWA Time Mgmt (1-5)", 16),  # O
        ("AWA Avg", 10),  # P
        ("Sleep by 11?", 11),  # Q
        ("AWA Notes", 30),  # R
        ("Top 3 Weak Topics / Types", 34),  # S
        ("Tomorrow Focus", 30),  # T
    ]
    add_headers(ws, cols)
    max_row = 500

    for r in range(2, max_row + 1):
        ws.cell(r, 1).number_format = DATE_FMT
        for c in [3, 4, 5, 6, 7]:
            ws.cell(r, c).number_format = "0%"
        ws.cell(r, 16).number_format = "0.0"
        ws.cell(r, 7, f'=IF(COUNTA(D{r}:F{r})=0,"",AVERAGE(D{r}:F{r}))')
        ws.cell(r, 16, f'=IF(COUNTA(L{r}:O{r})=0,"",AVERAGE(L{r}:O{r}))')

    style_data_range(ws, 2, max_row, len(cols))
    add_table(ws, f"A1:{get_column_letter(len(cols))}{max_row}", "tblDailyChecklist")

    add_list_validation(ws, 8, "=Lists!$L$2:$L$20", max_row)  # Timing issue
    for col in [12, 13, 14, 15]:
        add_list_validation(ws, col, "=Lists!$O$2:$O$10", max_row)  # AWA rating
    add_list_validation(ws, 17, "=Lists!$I$2:$I$10", max_row)  # Sleep by 11?

    ws.conditional_formatting.add(
        f"C2:G{max_row}",
        FormulaRule(
            formula=['AND(C2<>"",C2<0.6)'],
            fill=PatternFill("solid", fgColor="F4CCCC"),
        ),
    )
    ws.conditional_formatting.add(
        f"I2:I{max_row}",
        FormulaRule(
            formula=['AND(I2<>"",I2>=5)'],
            fill=PatternFill("solid", fgColor="FFF2CC"),
        ),
    )
    ws.conditional_formatting.add(
        f"P2:P{max_row}",
        FormulaRule(
            formula=['AND(P2<>"",P2<3)'],
            fill=PatternFill("solid", fgColor="FCE4D6"),
        ),
    )


# ==========================================
# Combined dashboard
# ==========================================
def build_dashboard_sheet(wb):
    ws = wb.create_sheet("Dashboard")

    ws["A1"] = "GRE Dashboard (Prep + Evaluation)"
    ws["A1"].font = Font(bold=True, size=14, color="FFFFFF")
    ws["A1"].fill = HEADER_FILL
    ws.merge_cells("A1:E1")
    ws.row_dimensions[1].height = 24

    ws.column_dimensions["A"].width = 34
    ws.column_dimensions["B"].width = 18
    ws.column_dimensions["C"].width = 2
    ws.column_dimensions["D"].width = 34
    ws.column_dimensions["E"].width = 18

    # Left block: prep progress
    ws["A3"] = "Prep Progress"
    ws["A3"].font = Font(bold=True)
    ws["A3"].fill = SUBHEADER_FILL
    ws["A3"].border = THIN_GRAY

    left_metrics = [
        ("Days completed", '=COUNTIF(Plan!I:I,"Completed")'),
        ("Days in progress", '=COUNTIF(Plan!I:I,"In progress")'),
        ("Overall plan completion", "=IFERROR(AVERAGE(Plan!J:J),0)"),
        ("Milestones completed", '=COUNTIFS(Plan!H:H,"<>",Plan!I:I,"Completed")'),
        ("Avg hours done", "=IFERROR(AVERAGE(Plan!L:L),0)"),
        ("Avg Quant accuracy", "=IFERROR(AVERAGE(Plan!M:M),0)"),
        ("Avg Verbal accuracy", "=IFERROR(AVERAGE(Plan!N:N),0)"),
        ("AWA sessions marked done", '=COUNTIF(Plan!O:O,"Yes")'),
        ("Vocab words logged", "=COUNTA(Vocab!B:B)-1"),
        (
            "Vocab due today",
            '=COUNTIFS(Vocab!I:I,"<="&TODAY(),Vocab!I:I,">0",Vocab!J:J,"<>Yes")',
        ),
    ]

    percent_left = {
        "Overall plan completion",
        "Avg Quant accuracy",
        "Avg Verbal accuracy",
    }

    for i, (label, formula) in enumerate(left_metrics, start=4):
        ws[f"A{i}"] = label
        ws[f"B{i}"] = formula
        ws[f"A{i}"].fill = SUBHEADER_FILL
        ws[f"A{i}"].font = Font(bold=True)
        ws[f"A{i}"].border = THIN_GRAY
        ws[f"B{i}"].border = THIN_GRAY
        ws[f"A{i}"].alignment = LEFT_WRAP
        ws[f"B{i}"].alignment = CENTER
        if label in percent_left:
            ws[f"B{i}"].number_format = "0%"

    # Right block: mistakes + nightly checklist
    ws["D3"] = "Evaluation Metrics"
    ws["D3"].font = Font(bold=True)
    ws["D3"].fill = SUBHEADER_FILL
    ws["D3"].border = THIN_GRAY

    right_metrics = [
        (
            "Open mistake items",
            '=COUNTIFS(Mistake_Log!A:A,"<>",Mistake_Log!T:T,"<>Fixed")',
        ),
        ("Revisit items", '=COUNTIF(Mistake_Log!T:T,"Revisit")'),
        ("Fixed items", '=COUNTIF(Mistake_Log!T:T,"Fixed")'),
        ("Concept gaps", '=COUNTIF(Mistake_Log!L:L,"Concept gap")'),
        ("Careless errors", '=COUNTIF(Mistake_Log!L:L,"Careless error")'),
        ("Time pressure errors", '=COUNTIF(Mistake_Log!L:L,"Time pressure")'),
        ("Misread questions", '=COUNTIF(Mistake_Log!L:L,"Misread question")'),
        ("Strategy gaps", '=COUNTIF(Mistake_Log!L:L,"Strategy gap")'),
        (
            "Overdue revisits",
            '=COUNTIFS(Mistake_Log!R:R,"<"&TODAY(),Mistake_Log!T:T,"<>Fixed")',
        ),
        ("Avg Logical Verbal %", "=IFERROR(AVERAGE(Daily_Checklist!F:F),0)"),
        ("Avg AWA rating", "=IFERROR(AVERAGE(Daily_Checklist!P:P),0)"),
        ("Avg Careless Count / day", "=IFERROR(AVERAGE(Daily_Checklist!I:I),0)"),
    ]

    for i, (label, formula) in enumerate(right_metrics, start=4):
        ws[f"D{i}"] = label
        ws[f"E{i}"] = formula
        ws[f"D{i}"].fill = SUBHEADER_FILL
        ws[f"D{i}"].font = Font(bold=True)
        ws[f"D{i}"].border = THIN_GRAY
        ws[f"E{i}"].border = THIN_GRAY
        ws[f"D{i}"].alignment = LEFT_WRAP
        ws[f"E{i}"].alignment = CENTER
        if label == "Avg Logical Verbal %":
            ws[f"E{i}"].number_format = "0%"
        if label == "Avg AWA rating":
            ws[f"E{i}"].number_format = "0.0"

    # Coaching notes
    start_row = 18
    ws[f"A{start_row}"] = "Quick Coaching Notes"
    ws[f"A{start_row}"].font = Font(bold=True)
    ws[f"A{start_row}"].fill = SUBHEADER_FILL
    ws[f"A{start_row}"].border = THIN_GRAY

    notes = [
        "If Careless > Concept gaps, slow down and add a checking routine.",
        "If Time pressure is high, practice earlier skipping and strict pacing.",
        "If Vocab due is piling up, reduce new words for 1–2 days.",
        "AWA score improves fastest with structure + examples, not fancy vocabulary.",
    ]
    for i, txt in enumerate(notes, start=start_row + 1):
        ws[f"A{i}"] = txt
        ws[f"A{i}"].alignment = LEFT_WRAP
        ws[f"A{i}"].border = THIN_GRAY
        ws.merge_cells(f"A{i}:E{i}")
        ws[f"A{i}"].fill = PatternFill("solid", fgColor="F8FBFF")


# ==========================================
# Master workbook builder
# ==========================================
def build_gre_master_tracker(out_path="gre_master_tracker_unified.xlsx"):
    wb = Workbook()

    # Build sheets in friendly order
    build_home_sheet(wb)
    build_lists_sheet(wb)
    build_daily_template_sheet(wb)
    build_resource_map_sheet(wb)
    build_plan_sheet(wb)
    build_mistake_log_sheet(wb)
    build_vocab_sheet(wb)
    build_daily_checklist_sheet(wb)
    build_dashboard_sheet(wb)

    # Hide dropdown helper sheet
    wb["Lists"].sheet_state = "hidden"

    wb.save(out_path)
    return out_path


if __name__ == "__main__":
    output_file = build_gre_master_tracker("gre_master_tracker_unified.xlsx")
    print(f"Done: {output_file}")
