from pyscript import document, display

def general_weighted_average(e):
    document.getElementById("student_info").innerHTML = "" #all of these will clear previous outputs and like prevent stackingsof outputs
    document.getElementById("summary").innerHTML = ""
    document.getElementById("output").innerHTML = ""

            first_name = document.getElementById("first_name").value #these will get the names from html input
             last_name = document.getElementById("last_name").value

            science = float(document.getElementById("science").value or 0) #all of these will get the numerical grades from html input
            math = float(document.getElementById("math").value or 0)
            english = float(document.getElementById("english").value or 0)
            filipino = float(document.getElementById("filipino").value or 0)
            ict = float(document.getElementById("ict").value or 0)
            pe = float(document.getElementById("pe").value or 0)
            
# all of this will calculate the weighted sum and then the gwa
    weighted_sum = (science * 5 + math * 5 + english * 5 + filipino * 3 + ict * 2 + pe * 1)
    total_units = (5 * 3) + 3 + 2 + 1 
    gwa = weighted_sum / total_units

    display(f"Name: {first_name} {last_name}", target="student_info") #this is the message for the name part

    summary = f"""
    Science: {science:.0f}, \n
    Math: {math:.0f}, \n
    English: {english:.0f}, \n 
    Filipino: {filipino:.0f},  \n  
    ICT: {ict:.0f},  \n
    PE: {pe:.0f}
    """ #i used a multi line string to make it neater and this is bascialy going to show the message and round the numbers in 0 decimal places
    display(summary, target="summary")
    display(f"Your General Weighted Average is {gwa:.2f}" "◝(ᵔᗜᵔ)◜" , target="output")
