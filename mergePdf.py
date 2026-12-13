from pypdf import PdfWriter,PdfReader
import os





def mergePdf(path):
    
    files =[file for file in os.listdir(path) if file.endswith('pdf')]
    writer =  PdfWriter()
    for file in files:
        writer.append(f'{path}/{file}')
        writer.write("merge.pdf")

    writer.close()

mergePdf('./docs')


# reader = pypdf.PdfReader('./merge.pdf')


# for i in range(len(reader.pages)):
#     print(reader.pages[i].extract_text())
