from docxtpl import DocxTemplate

doc = DocxTemplate("hospital_temp.docx")

d = {
    "name": "ali",
    "age": 43,
    "gender": "male"
}
doc.render(d)
doc.save("hospital_temp1.docx")