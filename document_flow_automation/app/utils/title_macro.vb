Sub CreateTitlePage_GOST_19104_78()
    Dim doc As Document
    Dim s As Shape
    Dim w As Single, h As Single
    Dim topPos As Single
    Dim leftActive As Single, fullWidth As Single, thirdWidth As Single
    Dim mm As Single: mm = 2.835 ' 1 мм в пунктах

    Set doc = ActiveDocument
    Selection.InsertBreak Type:=wdPageBreak

    ' Размеры
    w = 210 * mm
    h = 297 * mm
    fullWidth = 190 * mm ' Активная ширина (210 - 20 слева)
    leftActive = 20 * mm ' Левая граница активной части
    thirdWidth = fullWidth / 3

    topPos = 0

    ' === Поле 1 ===
    Set s = AddTextbox(doc, leftActive, topPos, fullWidth, 10 * mm, "Поле 1 (по требованию заказчика)")
    topPos = topPos + 10 * mm

    ' === Поле 2 ===
    Set s = AddTextbox(doc, leftActive, topPos, fullWidth / 2, 30 * mm, "Поле 2 (не заполняется)")
    topPos = topPos + 30 * mm

    ' === Поле 3 ===
    Set s = AddTextbox(doc, leftActive, topPos, fullWidth, 51 * mm, "ПОЛНОЕ НАИМЕНОВАНИЕ ПРОГРАММЫ И ВИД ДОКУМЕНТА (ПОЛЕ 3)")
    topPos = topPos + 51 * mm

    ' === Поле 4 ===
    Set s = AddTextbox(doc, leftActive, topPos, fullWidth, 15 * mm, "Обозначение документа и вид носителя (Поле 4)")
    topPos = topPos + 15 * mm

    ' === Поле 5 ===
    Set s = AddTextbox(doc, leftActive + thirdWidth, topPos, thirdWidth, 7 * mm, "Объём документа: 20 стр. (Поле 5)")
    topPos = topPos + 7 * mm

    ' === Поле 6 ===
    Set s = AddTextbox(doc, leftActive, topPos, fullWidth / 2, 30 * mm, "Поле 6 (не заполняется)")
    topPos = topPos + 30 * mm

    ' === Поле 7 ===
    Set s = AddTextbox(doc, leftActive + thirdWidth, topPos, thirdWidth, 7 * mm, "2025 (Поле 7)")
    topPos = topPos + 7 * mm

    ' === Поле 9 ===
    Set s = AddTextbox(doc, leftActive + thirdWidth, topPos, thirdWidth, 7 * mm, "Изм. №1, №2 (Поле 9)")

    ' === Поле 10 ===
    Set s = AddTextbox(doc, leftActive + 2 * thirdWidth, topPos, thirdWidth, 7 * mm, "Литера А (Поле 10)")

    ' === Поле 8 (вертикальное) ===
    Dim tblShape As Shape
    Set tblShape = doc.Shapes.AddTextbox(msoTextOrientationVertical, 0, h / 4, 20 * mm, 148.5 * mm)
    With tblShape
        .TextFrame.TextRange.Text = "Отметка об учёте и хранении (Поле 8)"
        .TextFrame.TextRange.ParagraphFormat.Alignment = wdAlignParagraphCenter
        .Line.Visible = msoTrue
    End With

    ' === Граница справа 5 мм ===
    Set s = doc.Shapes.AddLine(w - 5 * mm, 0, w - 5 * mm, h)
    s.Line.ForeColor.RGB = RGB(0, 0, 0)
End Sub

Function AddTextbox(doc As Document, left As Single, top As Single, width As Single, height As Single, text As String) As Shape
    Dim s As Shape
    Set s = doc.Shapes.AddTextbox(Orientation:=msoTextOrientationHorizontal, _
        Left:=left, Top:=top, Width:=width, Height:=height)
    With s
        .Line.Visible = msoFalse
        .TextFrame.MarginLeft = 0
        .TextFrame.MarginRight = 0
        .TextFrame.MarginTop = 0
        .TextFrame.MarginBottom = 0
        .TextFrame.TextRange.Text = text
        .TextFrame.TextRange.ParagraphFormat.Alignment = wdAlignParagraphLeft
    End With
    Set AddTextbox = s
End Function
