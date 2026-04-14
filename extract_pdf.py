import PyPDF2

pdf_path = r"d:\projects\MicrosoftStock\Microsoft Stock Price Prediction with Machine Learning.pdf"

with open(pdf_path, 'rb') as file:
    reader = PyPDF2.PdfReader(file)
    text = ""
    for page in reader.pages:
        text += page.extract_text()

with open('problem_statement.txt', 'w', encoding='utf-8') as f:
    f.write(text)

print("Text extracted to problem_statement.txt")