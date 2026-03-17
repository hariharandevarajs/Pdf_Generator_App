#install package fpdf
#
# from fpdf import FPDF
#
# pdf=FPDF(orientation="P",unit="mm",format="A4")

# pdf.add_page()
#
# pdf.set_font(family="Times",style="B",size=12)
# pdf.cell(w=0, h=12, txt="hello world", align="L",#L- means left , #if you give w=20, it only take width 20, you can see that with the help of border
#          ln=1,border=1) #ln- means here breakline like if i give zero next line attach with this , so give one
# pdf.cell(w=0,h=15,txt="hello people",align="L",ln=1,border=1)
#
# pdf.output("output.pdf")
# --------------

'''if you want another page copy paste this code two times'''
# pdf.add_page()
#
# pdf.set_font(family="Times",style="B",size=12)
# pdf.cell(w=0, h=12, txt="hello world", align="L",#L- means left , #if you give w=20, it only take width 20, you can see that with the help of border
#          ln=1,border=1) #ln- means here breakline like if i give zero next line attach with this , so give one
# pdf.cell(w=0,h=15,txt="hello people",align="L",ln=1,border=1)
#
#
# pdf.add_page()
#
# pdf.set_font(family="Times",style="B",size=12)
# pdf.cell(w=0, h=12, txt="hello world", align="L",#L- means left , #if you give w=20, it only take width 20, you can see that with the help of border
#          ln=1,border=1) #ln- means here breakline like if i give zero next line attach with this , so give one
# pdf.cell(w=0,h=15,txt="hello people",align="L",ln=1,border=1)
#
# pdf.output("output.pdf")

# here we get output but console showing ln ,txt these are deprecated instead of this method we use below method
# -------------------


# from fpdf import FPDF,XPos,YPos
#
# pdf=FPDF(orientation="P",unit="mm",format="A4")
#
# pdf.add_page()
#
# pdf.set_font(family="Times",style="B",size=12)
#
# pdf.cell(w=0, h=12, text="hello world",
#          align="L",
#          new_x=XPos.LMARGIN, new_y=YPos.NEXT,
#          border=1)
#
# pdf.cell(w=0, h=15, text="hello people",
#          align="L",
#          new_x=XPos.LMARGIN, new_y=YPos.NEXT,
#          border=1)

# ----------2nd Page------------

# pdf.add_page()
#
# pdf.set_font(family="Times",style="B",size=12)
#
# pdf.cell(w=0, h=12, text="hello world",
#          align="L",
#          new_x=XPos.LMARGIN, new_y=YPos.NEXT,
#          border=1)
#
# pdf.cell(w=0, h=15, text="hello people",
#          align="L",
#          new_x=XPos.LMARGIN, new_y=YPos.NEXT,
#          border=1)
#
# pdf.output("output.pdf")

# ----------

# from fpdf import FPDF
# import pandas as pd
# df=pd.read_csv("topics.csv")
# pdf=FPDF(orientation="P",unit="mm",format="A4") #Full A4 Size =278
# pdf.set_auto_page_break(auto=False,margin=0)
#
# for index,row in df.iterrows():
#     print(f"index:{index},{row[0]},{row[1]},{row[2]}")
#     pdf.add_page()
#     pdf.set_font(family="Times",style="B",size=24)
#     pdf.set_text_color(109,109,109)
#     pdf.cell(w=0, h=12, txt=f"{row['Topic']}", align="L",
#          ln=1)
#     # pdf.line(x1,y1,x2,y2)
#     pdf.line(10,20,280,20)
#     pdf.ln(265)
#     pdf.set_font(family="Times", style="B", size=12)
#     pdf.cell(0, 10, text=f"{row[1]}", align="R")
#
#     for i in range(row['Pages']-1):
#
#         pdf.add_page()
#         pdf.ln(278)
#         pdf.set_font(family="Times", style="B", size=12)
#         pdf.cell(0, 10, text=f"{row[1]}", align="R")
#
# pdf.output("output1.pdf")

# ------------------------------ practice purpose------------------

# from fpdf import FPDF
# import pandas as pd
#
# df=pd.read_csv("topics.csv")
#
# pdf = FPDF(orientation="P",unit="mm",format="A4",)
# pdf.set_auto_page_break(auto="False",margin=0)
#
#
#
# for index,item in df.iterrows():
#     print(f"{item['Order']},{item['Topic']},{item['Pages']}")
#
#
#     pdf.add_page()
#     pdf.set_font(family="Times", style="B", size=24)
#     pdf.cell(w=0,h=12,txt=f"{item['Topic']}",ln=1,align="L")
#     pdf.line(10,25,200,25)
#     pdf.ln(258)
#     pdf.set_font(family="Times", style="B", size=12)
#     pdf.cell(w=0, h=12, txt=f"{item['Topic']}", ln=1, align="R")
#
#     for i in range(item['Pages']-1):
#         pdf.add_page()
#         pdf.ln(272)
#         pdf.set_font(family="Times", style="B", size=12)
#         pdf.cell(w=0, h=12, txt=f"{item['Topic']}", ln=1, align="R")
#
# pdf.output("test.pdf")

# -------------------
'''
lined pdf 
'''
# from fpdf import FPDF
# import pandas as pd
#
# df=pd.read_csv("topics.csv")
#
# pdf = FPDF(orientation="P",unit="mm",format="A4",)
# pdf.set_auto_page_break(auto="False",margin=0)
#
#
#
# for index,item in df.iterrows():
#     print(f"{item['Order']},{item['Topic']},{item['Pages']}")
#
#
#     pdf.add_page()
#     pdf.set_font(family="Times", style="B", size=24)
#     pdf.cell(w=0,h=12,txt=f"{item['Topic']}",ln=1,align="L")
#     pdf.line(10,25,200,25)
#
#     '''
#     for line setup here - height start from 25 upto 278 , gap 10
#     '''
#     for i in range(25,278,10):
#         print(f"lined:{i}")
#         pdf.line(10, i, 200, i)
#     pdf.ln(258)
#     pdf.set_font(family="Times", style="B", size=12)
#     pdf.cell(w=0, h=12, txt=f"{item['Topic']}", ln=1, align="R")
#
#     for i in range(item['Pages']-1):
#         pdf.add_page()
#         for i in range(25, 278, 10):
#             print(f"lined:{i}")
#             pdf.line(10, i, 200, i)
#
#         pdf.ln(272)
#         pdf.set_font(family="Times", style="B", size=12)
#         pdf.cell(w=0, h=12, txt=f"{item['Topic']}", ln=1, align="R")
#
# pdf.output("test.pdf")























