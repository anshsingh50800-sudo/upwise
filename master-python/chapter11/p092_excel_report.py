from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font

sales = [("North", 120_000), ("South", 95_500),
         ("West", 143_250)]
wb = Workbook()
ws = wb.active
ws.title = "Q4"
ws.append(["Region", "Sales (₹)"])
for row in sales:
    ws.append(row)
ws["A5"], ws["B5"] = "Total", "=SUM(B2:B4)"   # formula
for cell in ws[1] + ws[5]:
    cell.font = Font(bold=True)
ws.column_dimensions["B"].width = 14
wb.save("sales.xlsx")

ws2 = load_workbook("sales.xlsx")["Q4"]           # read it back
for row in ws2.iter_rows(min_row=2, values_only=True):
    print(row)
