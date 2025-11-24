from pyscript import document

def calculate(event):
    first_name = document.getElementById("firstName").value
    last_name = document.getElementById("lastName").value
    math = float(document.getElementById("math").value)
    english = float(document.getElementById("english").value)
    filipino = float(document.getElementById("filipino").value)
    science = float(document.getElementById("science").value)
    pe = float(document.getElementById("pe").value)
    history = float(document.getElementById("history").value)

    avg= (math + english + filipino + science + pe + history)/ 6

    gwa = (
     f"Student Name {first_name}   {last_name}\n"
     f"Math {math}\n"
     f"English {english}\n"
     f" Filipino {filipino}\n"
     f"Science {science}\n"
     f" PE {pe}\n"
     f" History {history}\n"
     f"----------------------------\n"
     f"AVERAGE:   {avg:.2f}"
    )

    document.getElementById("result").innerText = gwa