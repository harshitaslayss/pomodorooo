from tkinter import *
from xml.etree.ElementPath import xpath_tokenizer

window= Tk()
window.config(width=400,height=400)
window.title("Kilometers to Miles converter")
window.config(padx=50, pady=50)

#input
miles_input= Entry()
miles_input.grid(row=0,column=1)
miles_input.config(width=10)


#text-miles
miles_text= Label(text="  miles", font=("Arial", 15))
miles_text.grid(row=0,column=2)


#text-is equal to
is_equal_to= Label(text="is equal to", font=("Arial", 15))
is_equal_to.grid(row=1,column=0)

#result
result_in_km= Label(text="0", font=("Arial", 15))
result_in_km.grid(row=1,column=1)
result_in_km.config(padx=10,pady=10)

#text-kms
kms_text= Label(text=" kms", font=("Arial", 15))
kms_text.grid(row=1,column=2)


# convert miles to kms:
def convert_to_km():
    miles= float(miles_input.get())
    km= round(miles*1.609,2)
    result_in_km.config(text=f"{km}")



#button
button= Button(text="Calculate", command=convert_to_km)
button.config(padx=10,pady=10)
button.grid(row=2,column=1)


















window.mainloop()