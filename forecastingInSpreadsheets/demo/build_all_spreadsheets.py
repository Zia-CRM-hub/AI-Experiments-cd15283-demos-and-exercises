"""
Build all three Exercise 1.2 spreadsheets:
  - demo/bakery_sales_demo.xlsx    (forward projection from day 731, for screen recording)
  - starter/bakery_sales_starter.xlsx  (data + empty columns, for students)
  - solution/bakery_sales_solution.xlsx (holdout validation: forecast days 718-731 from training 1-717)
"""

import csv
import datetime
from pathlib import Path

import openpyxl
from openpyxl.chart import LineChart, Reference
from openpyxl.chart.series import SeriesLabel
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter

# ---------------------------------------------------------------------------
# Load data
# ---------------------------------------------------------------------------
data_path = Path(__file__).parent.parent / "data" / "bakery_sales.csv"
rows = []
with open(data_path) as f:
    reader = csv.DictReader(f)
    for r in reader:
        rows.append((datetime.date.fromisoformat(r["date"]), int(r["loaves_sold"])))

N = len(rows)  # 731
TRAIN_END = 717  # last training day (1-indexed; row 717+1=718 in sheet)
HOLDOUT_DAYS = 14  # days 718-731
HOLDOUT_START_ROW = TRAIN_END + 2  # row 719 = day 718
HOLDOUT_END_ROW = N + 1  # row 732 = day 731

# Large readable font for screen recording
BODY_FONT = Font(size=14)
HEADER_FONT = Font(color="FFFFFF", bold=True, size=14)
TOTAL_FONT = Font(bold=True, size=14)


def _apply_body_font(ws, row, col):
    cell = ws.cell(row=row, column=col)
    cell.font = BODY_FONT
    return cell


def build_demo_spreadsheet(out_path: Path):
    """Demo: forward projection from day 731 to days 732-746."""
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Bakery Forecast"

    headers = ["Date", "Loaves Sold", "Naive Forecast", "7-Day MA", "30-Day MA", "Trend Forecast"]
    header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
    for col_idx, h in enumerate(headers, 1):
        cell = ws.cell(row=1, column=col_idx, value=h)
        cell.fill = header_fill
        cell.font = HEADER_FONT

    for i, (date, sales) in enumerate(rows):
        row_num = i + 2
        _apply_body_font(ws, row_num, 1).value = date
        ws.cell(row=row_num, column=1).number_format = "YYYY-MM-DD"
        _apply_body_font(ws, row_num, 2).value = sales
        for col in range(3, 7):
            _apply_body_font(ws, row_num, col)

    last_data_row = N + 1  # 732

    last_date = rows[-1][0]
    for d in range(1, HOLDOUT_DAYS + 1):
        row_num = last_data_row + d
        _apply_body_font(ws, row_num, 1).value = last_date + datetime.timedelta(days=d)
        ws.cell(row=row_num, column=1).number_format = "YYYY-MM-DD"
        for col in range(2, 7):
            _apply_body_font(ws, row_num, col)

    last_forecast_row = last_data_row + HOLDOUT_DAYS  # 746

    # Naive
    for row_num in range(last_data_row + 1, last_forecast_row + 1):
        _apply_body_font(ws, row_num, 3).value = f"=B{last_data_row}"

    # 7-day MA
    for row_num in range(last_data_row + 1, last_forecast_row + 1):
        _apply_body_font(ws, row_num, 4).value = f"=AVERAGE(B{last_data_row-6}:B{last_data_row})"

    # 30-day MA
    for row_num in range(last_data_row + 1, last_forecast_row + 1):
        _apply_body_font(ws, row_num, 5).value = f"=AVERAGE(B{last_data_row-29}:B{last_data_row})"

    # TREND
    for row_num in range(2, last_forecast_row + 1):
        _apply_body_font(ws, row_num, 6).value = (
            f"=TREND(B$2:B${last_data_row},A$2:A${last_data_row},A{row_num})"
        )

    # Chart — positioned on the right side of the sheet (column M)
    chart = LineChart()
    chart.title = "Bakery Sales: Actuals vs. Forecasts"
    chart.y_axis.title = "Loaves Sold"
    chart.x_axis.title = "Date"
    chart.style = 10
    chart.width = 28
    chart.height = 14

    chart_start_row = last_data_row - 89
    chart_end_row = last_forecast_row
    dates_ref = Reference(ws, min_col=1, min_row=chart_start_row, max_row=chart_end_row)

    demo_headers = ["Loaves Sold", "Naive Forecast", "7-Day MA", "30-Day MA", "Trend Forecast"]
    for idx, col in enumerate(range(2, 7)):
        data_ref = Reference(ws, min_col=col, min_row=chart_start_row, max_row=chart_end_row)
        chart.add_data(data_ref, titles_from_data=False)
        chart.series[-1].title = SeriesLabel(v=demo_headers[idx])

    chart.set_categories(dates_ref)
    chart.x_axis.numFmt = "YYYY-MM-DD"
    chart.x_axis.majorUnit = 30
    ws.add_chart(chart, "M2")  # right side of the sheet

    ws.column_dimensions["A"].width = 16
    for col in range(2, 7):
        ws.column_dimensions[get_column_letter(col)].width = 18

    wb.save(out_path)
    print(f"  Created: {out_path}  [demo: forward projection + chart]")


def build_starter_spreadsheet(out_path: Path):
    """Starter: data only, empty forecast columns."""
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Bakery Forecast"

    headers = ["Date", "Loaves Sold", "Naive Forecast", "7-Day MA", "30-Day MA", "Trend Forecast"]
    header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
    for col_idx, h in enumerate(headers, 1):
        cell = ws.cell(row=1, column=col_idx, value=h)
        cell.fill = header_fill
        cell.font = HEADER_FONT

    for i, (date, sales) in enumerate(rows):
        row_num = i + 2
        _apply_body_font(ws, row_num, 1).value = date
        ws.cell(row=row_num, column=1).number_format = "YYYY-MM-DD"
        _apply_body_font(ws, row_num, 2).value = sales
        for col in range(3, 7):
            _apply_body_font(ws, row_num, col)

    ws.column_dimensions["A"].width = 16
    for col in range(2, 7):
        ws.column_dimensions[get_column_letter(col)].width = 18

    wb.save(out_path)
    print(f"  Created: {out_path}  [starter: data only]")


def build_solution_spreadsheet(out_path: Path):
    """Solution: holdout validation. Forecast days 718-731 from training 1-717."""
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Holdout Validation"

    headers = [
        "Date", "Loaves Sold",
        "Naive Forecast", "7-Day MA", "30-Day MA", "Trend Forecast",
        "Naive Error", "MA7 Error", "MA30 Error", "Trend Error",
    ]
    header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
    for col_idx, h in enumerate(headers, 1):
        cell = ws.cell(row=1, column=col_idx, value=h)
        cell.fill = header_fill
        cell.font = HEADER_FONT

    # All 731 days of data
    for i, (date, sales) in enumerate(rows):
        row_num = i + 2
        _apply_body_font(ws, row_num, 1).value = date
        ws.cell(row=row_num, column=1).number_format = "YYYY-MM-DD"
        _apply_body_font(ws, row_num, 2).value = sales
        for col in range(3, 11):
            _apply_body_font(ws, row_num, col)

    train_end_row = TRAIN_END + 1  # row 718 = day 717

    # Forecasts for holdout days 718-731 (rows 719-732), using training period only
    for row_num in range(HOLDOUT_START_ROW, HOLDOUT_END_ROW + 1):
        _apply_body_font(ws, row_num, 3).value = f"=B{train_end_row}"
        _apply_body_font(ws, row_num, 4).value = f"=AVERAGE(B{train_end_row-6}:B{train_end_row})"
        _apply_body_font(ws, row_num, 5).value = f"=AVERAGE(B{train_end_row-29}:B{train_end_row})"
        _apply_body_font(ws, row_num, 6).value = (
            f"=TREND(B$2:B${train_end_row},A$2:A${train_end_row},A{row_num})"
        )

    # Error columns: ABS(forecast - actual) for holdout rows
    for row_num in range(HOLDOUT_START_ROW, HOLDOUT_END_ROW + 1):
        _apply_body_font(ws, row_num, 7).value = f"=ABS(C{row_num}-B{row_num})"
        _apply_body_font(ws, row_num, 8).value = f"=ABS(D{row_num}-B{row_num})"
        _apply_body_font(ws, row_num, 9).value = f"=ABS(E{row_num}-B{row_num})"
        _apply_body_font(ws, row_num, 10).value = f"=ABS(F{row_num}-B{row_num})"

    # Total error row
    total_row = HOLDOUT_END_ROW + 2  # row 734
    ws.cell(row=total_row, column=1, value="Total Error").font = TOTAL_FONT
    ws.cell(row=total_row, column=7, value=f"=SUM(G{HOLDOUT_START_ROW}:G{HOLDOUT_END_ROW})").font = TOTAL_FONT
    ws.cell(row=total_row, column=8, value=f"=SUM(H{HOLDOUT_START_ROW}:H{HOLDOUT_END_ROW})").font = TOTAL_FONT
    ws.cell(row=total_row, column=9, value=f"=SUM(I{HOLDOUT_START_ROW}:I{HOLDOUT_END_ROW})").font = TOTAL_FONT
    ws.cell(row=total_row, column=10, value=f"=SUM(J{HOLDOUT_START_ROW}:J{HOLDOUT_END_ROW})").font = TOTAL_FONT

    # Chart: last 30 days of training + holdout period — positioned on the right
    chart = LineChart()
    chart.title = "Holdout Validation: Actuals vs. Forecasts (Days 700-731)"
    chart.y_axis.title = "Loaves Sold"
    chart.x_axis.title = "Date"
    chart.style = 10
    chart.width = 28
    chart.height = 14

    chart_start_row = 700 + 1  # row 701 = day 700
    chart_end_row = HOLDOUT_END_ROW
    dates_ref = Reference(ws, min_col=1, min_row=chart_start_row, max_row=chart_end_row)

    # Actuals (col B), Naive (C), MA7 (D), MA30 (E), TREND (F)
    sol_headers = ["Loaves Sold", "Naive Forecast", "7-Day MA", "30-Day MA", "Trend Forecast"]
    for idx, col in enumerate(range(2, 7)):
        data_ref = Reference(ws, min_col=col, min_row=chart_start_row, max_row=chart_end_row)
        chart.add_data(data_ref, titles_from_data=False)
        chart.series[-1].title = SeriesLabel(v=sol_headers[idx])

    chart.set_categories(dates_ref)
    chart.x_axis.numFmt = "YYYY-MM-DD"
    chart.x_axis.majorUnit = 7
    ws.add_chart(chart, "M736")  # right side of the sheet

    # Column widths
    ws.column_dimensions["A"].width = 16
    for col in range(2, 11):
        ws.column_dimensions[get_column_letter(col)].width = 18

    wb.save(out_path)
    print(f"  Created: {out_path}  [solution: holdout validation]")


# ---------------------------------------------------------------------------
# Build all three
# ---------------------------------------------------------------------------
base = Path(__file__).parent.parent
print("Building Exercise 1.2 spreadsheets...\n")

build_demo_spreadsheet(base / "demo" / "bakery_sales_demo.xlsx")
build_starter_spreadsheet(base / "starter" / "bakery_sales_starter.xlsx")
build_solution_spreadsheet(base / "solution" / "bakery_sales_solution.xlsx")

print("\nDone! Upload to Google Sheets — formulas auto-convert.")
print("\nNOTE: The formula bar visibility is an Excel/Sheets application setting.")
print("Before recording, ensure the formula bar is visible in your spreadsheet app.")
