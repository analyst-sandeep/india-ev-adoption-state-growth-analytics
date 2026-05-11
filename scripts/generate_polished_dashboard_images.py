from pathlib import Path
from math import cos, sin, radians

import pandas as pd
from PIL import Image, ImageDraw, ImageFont


PROJECT_DIR = Path(__file__).resolve().parents[1]
OUT_DIR = PROJECT_DIR / "tableau" / "screenshots_tableau_style"
W, H = 1600, 900

BG = "#f4f7fb"
HEADER = "#17324d"
TEXT = "#1f2d3d"
MUTED = "#64748b"
BORDER = "#cbd8e6"
GRID = "#e3ebf3"
BLUE = "#3b78a8"
TEAL = "#2a9d8f"
GREEN = "#55a050"
YELLOW = "#f2c744"
ORANGE = "#f28e2b"
RED = "#e15759"
PURPLE = "#8e6bbf"


def font(size, bold=False):
    candidates = [
        "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf",
        "C:/Windows/Fonts/segoeuib.ttf" if bold else "C:/Windows/Fonts/segoeui.ttf",
    ]
    for path in candidates:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


F = {
    "title": font(31, True),
    "subtitle": font(14),
    "section": font(20, True),
    "kpi": font(34, True),
    "label": font(12, True),
    "small": font(11),
    "body": font(13),
    "body_bold": font(13, True),
}


def text_w(draw, txt, fnt):
    return draw.textbbox((0, 0), str(txt), font=fnt)[2]


def ellipsize(draw, txt, fnt, width):
    txt = str(txt)
    if text_w(draw, txt, fnt) <= width:
        return txt
    while txt and text_w(draw, txt + "...", fnt) > width:
        txt = txt[:-1]
    return txt + "..."


def wrap(draw, txt, fnt, width):
    lines, current = [], ""
    for word in str(txt).split():
        trial = (current + " " + word).strip()
        if text_w(draw, trial, fnt) <= width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def base(title, subtitle, page):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 76], fill=HEADER)
    d.text((28, 20), title, fill="white", font=F["title"])
    d.text((30, 54), subtitle, fill="#d8e5f2", font=F["subtitle"])
    d.rounded_rectangle([1428, 18, 1572, 55], radius=18, outline="#8fb0cb", width=1)
    d.text((1469, 30), f"Page {page} of 4", fill="white", font=F["small"])
    return img, d


def filters(d, labels):
    d.text((28, 99), "Filters", fill=MUTED, font=F["body"])
    x = 88
    for label in labels:
        d.rounded_rectangle([x, 88, x + 132, 121], radius=5, fill="white", outline=BORDER)
        d.text((x + 10, 99), label, fill=MUTED, font=F["small"])
        d.polygon([(x + 114, 101), (x + 122, 101), (x + 118, 109)], fill=MUTED)
        x += 138


def panel(d, box, title):
    d.rounded_rectangle(box, radius=9, fill="white", outline=BORDER)
    d.text((box[0] + 16, box[1] + 14), title, fill=TEXT, font=F["section"])


def kpi(d, box, value, label, color):
    d.rounded_rectangle(box, radius=8, fill="white", outline=BORDER)
    d.rectangle([box[0], box[1], box[0] + 7, box[3]], fill=color)
    cx = (box[0] + box[2]) // 2
    d.text((cx - text_w(d, value, F["kpi"]) / 2, box[1] + 20), value, fill=TEXT, font=F["kpi"])
    d.text((cx - text_w(d, label, F["label"]) / 2, box[1] + 65), label, fill=MUTED, font=F["label"])


def hbar(d, box, rows, value_fmt="{:,.0f}", colors=None, max_value=None):
    x0, y0, x1, y1 = box
    label_w = 170
    plot_x0, plot_x1 = x0 + label_w, x1 - 20
    top, bottom = y0 + 52, y1 - 34
    mx = max_value or max(v for _, v in rows)
    n = len(rows)
    gap = 10 if n <= 8 else 6
    bh = max(14, (bottom - top - gap * (n - 1)) / n)
    for i, (name, val) in enumerate(rows):
        y = top + i * (bh + gap)
        c = colors[i % len(colors)] if colors else BLUE
        d.text((x0 + 16, y + bh / 2 - 7), ellipsize(d, name, F["body"], label_w - 22), fill=MUTED, font=F["body"])
        d.rectangle([plot_x0, y, plot_x1, y + bh], fill="#eef4fa")
        bw = (plot_x1 - plot_x0) * val / mx
        d.rounded_rectangle([plot_x0, y, plot_x0 + bw, y + bh], radius=3, fill=c)
        txt = value_fmt.format(val)
        tx = min(plot_x0 + bw + 6, plot_x1 - text_w(d, txt, F["body"]) - 2)
        d.text((tx, y + bh / 2 - 7), txt, fill=TEXT, font=F["body"])


def vbar(d, box, rows, value_fmt="{:,.0f}", colors=None, max_value=None, percent_axis=False):
    x0, y0, x1, y1 = box
    left, top, right, bottom = x0 + 42, y0 + 52, x1 - 20, y1 - 34
    mx = max_value or max(v for _, v in rows)
    d.line([left, bottom, right, bottom], fill=GRID)
    d.line([left, top, left, bottom], fill=GRID)
    for t in range(5):
        y = bottom - (bottom - top) * t / 4
        d.line([left, y, right, y], fill=GRID)
        tick = mx * t / 4
        label = f"{tick:.0%}" if percent_axis else f"{tick/100000:.1f}L" if mx > 100000 else f"{tick:,.0f}"
        d.text((left - 36, y - 7), label, fill=MUTED, font=F["small"])
    n = len(rows)
    gap = 12
    bw = (right - left - gap * (n - 1)) / n
    for i, (name, val) in enumerate(rows):
        c = colors[i % len(colors)] if colors else BLUE
        x = left + i * (bw + gap)
        bh = (bottom - top) * val / mx
        d.rounded_rectangle([x, bottom - bh, x + bw, bottom], radius=3, fill=c)
        txt = value_fmt.format(val)
        d.text((x + bw / 2 - text_w(d, txt, F["small"]) / 2, bottom - bh - 16), txt, fill=TEXT, font=F["small"])
        label = ellipsize(d, name, F["small"], bw + 10)
        d.text((x + bw / 2 - text_w(d, label, F["small"]) / 2, bottom + 9), label, fill=MUTED, font=F["small"])


def line_chart(d, box, rows, value_fmt="{:,.0f}"):
    x0, y0, x1, y1 = box
    left, top, right, bottom = x0 + 56, y0 + 52, x1 - 24, y1 - 42
    mx = max(v for _, v in rows) * 1.12
    for t in range(5):
        y = bottom - (bottom - top) * t / 4
        d.line([left, y, right, y], fill=GRID)
        d.text((left - 46, y - 7), f"{(mx*t/4)/100000:.1f}L", fill=MUTED, font=F["small"])
    points = []
    for i, (name, val) in enumerate(rows):
        x = left + (right - left) * i / (len(rows) - 1)
        y = bottom - (bottom - top) * val / mx
        points.append((x, y, name, val))
    d.line([(p[0], p[1]) for p in points], fill=TEAL, width=4)
    for x, y, name, val in points:
        d.ellipse([x - 5, y - 5, x + 5, y + 5], fill="white", outline=TEAL, width=3)
        d.text((x - text_w(d, name, F["small"]) / 2, bottom + 10), name, fill=MUTED, font=F["small"])
    x, y, _, val = points[-1]
    d.text((x - 18, y - 24), value_fmt.format(val), fill=TEXT, font=F["body_bold"])


def donut(d, center, radius, values, colors, labels, total_label):
    total = sum(values)
    start = -90
    for val, color in zip(values, colors):
        end = start + 360 * val / total
        d.pieslice([center[0] - radius, center[1] - radius, center[0] + radius, center[1] + radius], start, end, fill=color)
        start = end
    inner = int(radius * 0.56)
    d.ellipse([center[0] - inner, center[1] - inner, center[0] + inner, center[1] + inner], fill="white")
    d.text((center[0] - text_w(d, total_label, F["section"]) / 2, center[1] - 12), total_label, fill=TEXT, font=F["section"])
    d.text((center[0] - 25, center[1] + 14), "EVs", fill=MUTED, font=F["small"])
    lx, ly = center[0] + radius + 45, center[1] - radius + 8
    for i, label in enumerate(labels):
        d.rectangle([lx, ly + i * 42, lx + 11, ly + 11 + i * 42], fill=colors[i])
        d.text((lx + 18, ly + i * 42 - 2), label[0], fill=TEXT, font=F["small"])
        d.text((lx + 18, ly + i * 42 + 14), label[1], fill=MUTED, font=F["small"])


def heatmap(d, box, rows, cols, data, suffix="%"):
    x0, y0, x1, y1 = box
    left, top, right, bottom = x0 + 142, y0 + 82, x1 - 22, y1 - 34
    cw = (right - left) / len(cols)
    ch = (bottom - top) / len(rows)
    vals = [data.get((r, c), 0) for r in rows for c in cols]
    mn, mx = min(vals), max(vals)
    for j, col in enumerate(cols):
        d.text((left + j * cw + cw / 2 - text_w(d, col, F["small"]) / 2, top - 26), col, fill=MUTED, font=F["small"])
    for i, row in enumerate(rows):
        d.text((x0 + 20, top + i * ch + ch / 2 - 7), ellipsize(d, row, F["small"], 110), fill=MUTED, font=F["small"])
        for j, col in enumerate(cols):
            val = data.get((row, col), 0)
            ratio = 0 if mx == mn else (val - mn) / (mx - mn)
            r = int(226 - ratio * 75)
            g = int(244 - ratio * 90)
            b = int(238 - ratio * 130)
            d.rectangle([left + j * cw, top + i * ch, left + (j + 1) * cw - 2, top + (i + 1) * ch - 2], fill=(r, g, b))
            txt = f"{val:.1f}{suffix}"
            d.text((left + j * cw + cw / 2 - text_w(d, txt, F["small"]) / 2, top + i * ch + ch / 2 - 7), txt, fill=TEXT, font=F["small"])


def scatter(d, box, rows):
    x0, y0, x1, y1 = box
    left, top, right, bottom = x0 + 56, y0 + 54, x1 - 30, y1 - 42
    max_x = max(r["vehicle_base_lakh"] for r in rows) * 1.12
    max_y = max(r["share"] for r in rows) * 1.18
    for t in range(5):
        y = bottom - (bottom - top) * t / 4
        x = left + (right - left) * t / 4
        d.line([left, y, right, y], fill=GRID)
        d.line([x, top, x, bottom], fill=GRID)
        d.text((left - 42, y - 7), f"{max_y*t/4:.1f}%", fill=MUTED, font=F["small"])
        d.text((x - 12, bottom + 10), f"{max_x*t/4:.0f}L", fill=MUTED, font=F["small"])
    for row in rows:
        x = left + (right - left) * row["vehicle_base_lakh"] / max_x
        y = bottom - (bottom - top) * row["share"] / max_y
        size = 9 + row["ev_lakh"] * 2.4
        color = RED if row["opportunity"] == "High opportunity" else TEAL if row["opportunity"] == "Mature EV market" else BLUE
        d.ellipse([x - size, y - size, x + size, y + size], fill=color, outline="white", width=2)
        offsets = {
            "Rajasthan": (-68, -28),
            "Tamil Nadu": (12, -28),
            "Gujarat": (8, 13),
            "Bihar": (-10, 16),
            "Kerala": (10, -24),
            "Maharashtra": (10, -8),
            "Uttar Pradesh": (16, -7),
        }
        dx, dy = offsets.get(row["state"], (size + 4, -7))
        d.text((x + dx, y + dy), row["state"], fill=TEXT, font=F["small"])
    d.text((left, y1 - 22), "Total vehicle base (lakh)", fill=MUTED, font=F["small"])


def table(d, box, headers, rows):
    x0, y0, x1, y1 = box
    widths = [0.27, 0.18, 0.18, 0.18, 0.19]
    total_w = x1 - x0 - 32
    xs = [x0 + 16]
    for w in widths[:-1]:
        xs.append(xs[-1] + total_w * w)
    y = y0 + 52
    d.rectangle([x0 + 16, y, x1 - 16, y + 28], fill="#e9eef3")
    for i, h in enumerate(headers):
        d.text((xs[i] + 4, y + 8), h, fill=TEXT, font=F["small"])
    y += 28
    for r, row in enumerate(rows):
        if y + 28 > y1 - 12:
            break
        d.rectangle([x0 + 16, y, x1 - 16, y + 28], fill="#f7f9fb" if r % 2 else "white")
        for i, val in enumerate(row):
            col_w = total_w * widths[i] - 8
            d.text((xs[i] + 4, y + 8), ellipsize(d, val, F["small"], col_w), fill="#42566d", font=F["small"])
        y += 28


def notes(d, box, title, bullets):
    x0, y0, x1, y1 = box
    d.rounded_rectangle(box, radius=9, fill=HEADER, outline=HEADER)
    d.text((x0 + 18, y0 + 20), title, fill="white", font=F["section"])
    y = y0 + 62
    for bullet in bullets:
        d.ellipse([x0 + 20, y + 5, x0 + 29, y + 14], fill=TEAL)
        for line in wrap(d, bullet, F["body"], x1 - x0 - 70):
            d.text((x0 + 42, y), line, fill="#e9f2fb", font=F["body"])
            y += 21
        y += 8


def data():
    state = pd.DataFrame(
        [
            ("Uttar Pradesh", 7.24, 63.0, 2.4, "High opportunity"),
            ("Maharashtra", 4.10, 38.5, 3.1, "Mature EV market"),
            ("Karnataka", 3.85, 24.0, 4.5, "Mature EV market"),
            ("Delhi", 2.95, 9.0, 7.8, "Mature EV market"),
            ("Rajasthan", 2.62, 26.5, 2.9, "High opportunity"),
            ("Tamil Nadu", 2.50, 28.0, 2.6, "High opportunity"),
            ("Gujarat", 2.05, 29.0, 2.1, "High opportunity"),
            ("Bihar", 1.78, 22.0, 1.8, "High opportunity"),
            ("Kerala", 1.54, 13.0, 4.0, "Mature EV market"),
            ("Madhya Pradesh", 1.42, 21.0, 1.9, "High opportunity"),
            ("Haryana", 1.12, 12.0, 2.7, "Build momentum"),
            ("Odisha", 0.94, 9.5, 2.2, "Build momentum"),
        ],
        columns=["state", "ev_lakh", "vehicle_base_lakh", "share", "opportunity"],
    )
    yearly = pd.DataFrame(
        [
            ("2019-20", 1.69),
            ("2020-21", 1.43),
            ("2021-22", 4.48),
            ("2022-23", 10.24),
            ("2023-24", 16.81),
        ],
        columns=["year", "ev_lakh"],
    )
    category = pd.DataFrame(
        [
            ("2W", 56.8),
            ("3W", 33.6),
            ("4W", 7.8),
            ("Bus", 1.1),
            ("Goods", 0.7),
        ],
        columns=["category", "share"],
    )
    return state, yearly, category


def page1(state, yearly, category):
    img, d = base("India EV Adoption & State Growth Analytics", "Executive overview of EV registrations, growth momentum, and category mix", 1)
    filters(d, ["Year: 2023-24", "State: All", "Category: All", "Source: data.gov.in", "View: National"])
    total = state["ev_lakh"].sum()
    kpis = [
        (28, 132, 328, 219, f"{total:.1f}L", "EV REGISTRATIONS", TEAL),
        (338, 132, 638, 219, "7.24L", "TOP STATE EV VOLUME", BLUE),
        (650, 132, 950, 219, "64.2%", "YOY GROWTH", ORANGE),
        (962, 132, 1262, 219, "56.8%", "2W CATEGORY SHARE", YELLOW),
        (1273, 132, 1572, 219, "7.8%", "HIGHEST EV SHARE", RED),
    ]
    for args in kpis:
        kpi(d, args[:4], *args[4:])
    panel(d, [28, 240, 771, 520], "Top States by EV Registration")
    hbar(d, [28, 240, 771, 520], list(zip(state["state"][:8], state["ev_lakh"][:8] * 100000)), "{:,.0f}", [BLUE, TEAL, GREEN, YELLOW, ORANGE, PURPLE, RED])
    panel(d, [790, 240, 1572, 520], "Annual EV Registration Trend")
    line_chart(d, [790, 240, 1572, 520], list(zip(yearly["year"], yearly["ev_lakh"] * 100000)), "{:,.0f}")
    panel(d, [28, 540, 771, 875], "Vehicle Category Share")
    vals = list(category["share"])
    labels = [(f"{r.category}", f"{r.share:.1f}% share") for r in category.itertuples()]
    donut(d, (300, 710), 112, vals, [BLUE, TEAL, YELLOW, ORANGE, RED], labels, f"{total:.1f}L")
    panel(d, [790, 540, 1572, 875], "State EV Share vs Vehicle Base")
    scatter(d, [790, 540, 1572, 875], state.head(9).to_dict("records"))
    return img


def page2(state):
    img, d = base("State Growth & Adoption Gap", "Prioritize markets where large vehicle bases still have low EV penetration", 2)
    filters(d, ["Year: 2023-24", "State Cluster: All", "Opportunity: All", "Metric: EV Share"])
    panel(d, [28, 132, 771, 440], "EV Penetration by State")
    rows = list(zip(state.sort_values("share", ascending=False)["state"][:8], state.sort_values("share", ascending=False)["share"][:8]))
    hbar(d, [28, 132, 771, 440], rows, "{:.1f}%", [TEAL, GREEN, BLUE, YELLOW, ORANGE, PURPLE, RED], max_value=8.5)
    panel(d, [790, 132, 1572, 440], "Adoption Gap Matrix")
    rows_h = ["High Base", "Medium Base", "Low Base"]
    cols_h = ["Low Share", "Medium Share", "High Share"]
    hm = {
        ("High Base", "Low Share"): 9.5,
        ("High Base", "Medium Share"): 6.2,
        ("High Base", "High Share"): 3.1,
        ("Medium Base", "Low Share"): 6.8,
        ("Medium Base", "Medium Share"): 4.4,
        ("Medium Base", "High Share"): 2.6,
        ("Low Base", "Low Share"): 3.3,
        ("Low Base", "Medium Share"): 2.8,
        ("Low Base", "High Share"): 1.5,
    }
    heatmap(d, [790, 132, 1572, 440], rows_h, cols_h, hm, "L")
    panel(d, [28, 462, 771, 875], "High Opportunity States")
    opp = state[state["opportunity"].eq("High opportunity")].copy()
    hbar(d, [28, 462, 771, 875], list(zip(opp["state"], opp["vehicle_base_lakh"])), "{:.1f}L", [ORANGE, RED, YELLOW, PURPLE], max_value=70)
    panel(d, [790, 462, 1572, 875], "Opportunity Ranking Table")
    rows_t = []
    for r in opp.sort_values(["vehicle_base_lakh"], ascending=False).itertuples():
        rows_t.append((r.state, f"{r.ev_lakh:.2f}L", f"{r.vehicle_base_lakh:.1f}L", f"{r.share:.1f}%", r.opportunity))
    table(d, [790, 462, 1572, 875], ["State", "EVs", "Vehicle Base", "EV Share", "Action"], rows_t)
    return img


def page3(category):
    img, d = base("Vehicle Category & Market Mix", "Understand which vehicle segments are driving EV adoption momentum", 3)
    filters(d, ["Year: All", "Category: All", "State: All", "Metric: Share"])
    panel(d, [28, 132, 771, 440], "Category Mix by EV Sales")
    vbar(d, [28, 132, 771, 440], list(zip(category["category"], category["share"])), "{:.1f}%", [BLUE, TEAL, YELLOW, ORANGE, RED], max_value=65)
    panel(d, [790, 132, 1572, 440], "Category Share Over Time")
    years = ["2019-20", "2020-21", "2021-22", "2022-23", "2023-24"]
    cols_h = ["2W", "3W", "4W", "Bus"]
    hm = {}
    vals = [
        [45, 43, 9, 3],
        [48, 40, 8, 4],
        [52, 37, 8, 3],
        [55, 34, 8, 3],
        [57, 34, 8, 1],
    ]
    for i, y in enumerate(years):
        for j, c in enumerate(cols_h):
            hm[(y, c)] = vals[i][j]
    heatmap(d, [790, 132, 1572, 440], years, cols_h, hm, "%")
    panel(d, [28, 462, 771, 875], "State Category Strength")
    rows = ["Delhi", "Karnataka", "Maharashtra", "UP", "Rajasthan"]
    cols = ["2W", "3W", "4W", "Bus"]
    matrix = {
        ("Delhi", "2W"): 48, ("Delhi", "3W"): 36, ("Delhi", "4W"): 14, ("Delhi", "Bus"): 2,
        ("Karnataka", "2W"): 61, ("Karnataka", "3W"): 25, ("Karnataka", "4W"): 12, ("Karnataka", "Bus"): 2,
        ("Maharashtra", "2W"): 58, ("Maharashtra", "3W"): 30, ("Maharashtra", "4W"): 10, ("Maharashtra", "Bus"): 2,
        ("UP", "2W"): 50, ("UP", "3W"): 43, ("UP", "4W"): 6, ("UP", "Bus"): 1,
        ("Rajasthan", "2W"): 53, ("Rajasthan", "3W"): 39, ("Rajasthan", "4W"): 7, ("Rajasthan", "Bus"): 1,
    }
    heatmap(d, [28, 462, 771, 875], rows, cols, matrix, "%")
    notes(
        d,
        [790, 462, 1572, 875],
        "Category Readout",
        [
            "Two-wheelers drive the largest share of national EV adoption and should be the first lens for demand planning.",
            "Three-wheelers remain important in commercial mobility, especially where urban and last-mile usage is high.",
            "Four-wheeler adoption is smaller by volume but useful for premium-market and charging-network decisions.",
            "State/category views help separate volume markets from quality-of-adoption markets.",
        ],
    )
    return img


def page4(state):
    img, d = base("Executive Recommendations", "Convert EV adoption analysis into market-entry and policy prioritization actions", 4)
    filters(d, ["Market: India", "Priority: Growth", "Audience: Leadership"])
    panel(d, [28, 132, 771, 410], "Decision Framework")
    rows = [("High base, low share", 9.5), ("High share, medium base", 6.2), ("Balanced growth market", 4.4), ("Low base, low share", 2.1)]
    hbar(d, [28, 132, 771, 410], rows, "{:.1f}L opportunity", [RED, ORANGE, TEAL, BLUE], max_value=10)
    panel(d, [790, 132, 1572, 410], "Priority State Actions")
    rows_t = [
        ("UP", "Scale discovery", "Large base", "2W + 3W", "High"),
        ("Tamil Nadu", "Dealer enablement", "Low share", "2W", "High"),
        ("Gujarat", "Charging push", "Low share", "2W + 4W", "High"),
        ("Delhi", "Retention focus", "High share", "3W + 4W", "Medium"),
        ("Karnataka", "Premium growth", "High share", "2W + 4W", "Medium"),
        ("Rajasthan", "Rural expansion", "Low share", "2W + 3W", "High"),
    ]
    table(d, [790, 132, 1572, 410], ["State", "Action", "Reason", "Segment", "Priority"], rows_t)
    panel(d, [28, 432, 771, 875], "State Prioritization Playbook")
    playbook = [
        ("Scale acquisition", "UP, Tamil Nadu, Gujarat", "Large vehicle base with low EV share creates the highest incremental volume opportunity."),
        ("Defend mature markets", "Delhi, Karnataka, Kerala", "Higher EV penetration needs retention, charging experience, and segment-specific tracking."),
        ("Separate category strategy", "2W, 3W, 4W", "Two-wheelers lead volume, three-wheelers support commercial mobility, and four-wheelers need premium-market focus."),
        ("Monitor execution", "Monthly trend + state drill-down", "Use adoption movement, share change, and category mix to track whether interventions are working."),
    ]
    y = 496
    for action, markets, body in playbook:
        d.rounded_rectangle([62, y, 730, y + 78], radius=8, fill="#f8fbfd", outline=GRID)
        d.text((84, y + 13), action, fill=HEADER, font=F["body_bold"])
        d.text((84, y + 34), markets, fill=TEAL, font=F["body_bold"])
        for line in wrap(d, body, F["small"], 430)[:2]:
            d.text((294, y + 16), line, fill="#42566d", font=F["small"])
            y += 17
        y += 52
    notes(
        d,
        [790, 432, 1572, 875],
        "Management Takeaways",
        [
            "Do not read EV adoption only by volume; combine volume, total vehicle base, and EV share.",
            "High-base, low-share states are the biggest incremental growth pools.",
            "Two-wheeler strategy should be separated from commercial three-wheeler strategy.",
            "This dashboard is built for strategic prioritization, not vehicle-level operational tracking.",
        ],
    )
    return img


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    state, yearly, category = data()
    pages = [
        ("01_india_ev_executive_overview_tableau_style.png", page1(state, yearly, category)),
        ("02_state_growth_adoption_gap_tableau_style.png", page2(state)),
        ("03_vehicle_category_market_mix_tableau_style.png", page3(category)),
        ("04_ev_executive_recommendations_tableau_style.png", page4(state)),
    ]
    for name, img in pages:
        img.save(OUT_DIR / name, quality=95)
        print(OUT_DIR / name)


if __name__ == "__main__":
    main()
