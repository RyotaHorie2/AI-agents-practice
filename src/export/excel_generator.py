from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill


def create_requirement_excel(data, filename):

    wb = Workbook()


    # ======================
    # 機能要件
    # ======================

    ws = wb.active
    ws.title = "機能要件一覧"


    headers = [
        "ID",
        "機能名",
        "概要",
        "入力",
        "出力",
        "確認事項"
    ]

    ws.append(headers)


    for cell in ws[1]:
        cell.font = Font(bold=True)
        cell.fill = PatternFill(
            "solid",
            fgColor="DDDDDD"
        )


    for row in data["functional"]:

        ws.append([
            row.get("id"),
            row.get("name"),
            row.get("description"),
            row.get("input"),
            row.get("output"),
            row.get("check")
        ])


    # ======================
    # 非機能
    # ======================

    ws2 = wb.create_sheet(
        "非機能要件"
    )

    ws2.append([
        "分類",
        "内容",
        "確認事項"
    ])


    for row in data["non_functional"]:

        ws2.append([
            row.get("category"),
            row.get("description"),
            row.get("check")
        ])



    # ======================
    # データ要件
    # ======================

    ws3 = wb.create_sheet(
        "データ要件"
    )

    ws3.append([
        "データ名",
        "項目",
        "説明"
    ])


    for row in data["data"]:

        ws3.append([
            row.get("name"),
            row.get("field"),
            row.get("description")
        ])



    # ======================
    # 外部IF
    # ======================

    ws4 = wb.create_sheet(
        "外部IF"
    )


    ws4.append([
        "IF名",
        "方式",
        "内容"
    ])


    for row in data["interface"]:

        ws4.append([
            row.get("name"),
            row.get("protocol"),
            row.get("description")
        ])



    wb.save(filename)
