from pyscript import document

def checkEligibility(e):
    # gets the user inputs from the HTML
    registered = document.getElementById("registered").value.lower()
    medical = document.getElementById("medical").value.lower()
    grade_input = document.getElementById("grade").value
    section = document.getElementById("section").value
    result_div = document.getElementById("result")

    # checks if all inputs are valid
    if not registered or not medical or not grade_input or not section:
        result_div.innerHTML = "Please fill out all fields."
        return

    # checks if the grade is valid
    try:
        grade = int(grade_input)
    except ValueError:
        result_div.innerHTML = "Please enter a valid grade level."
        return

    # checks grade level
    if grade < 7 or grade > 10:
        result_div.innerHTML = "Only Junior High School students (Grades 7-10) are eligible."
        return

    # registration check
    if registered != "yes":
        result_div.innerHTML = "Please complete your ONLINE REGISTRATION first."
        return

    # medical clearance check
    if medical != "yes":
        result_div.innerHTML = "Please receive your MEDICAL CLEARANCE before joining."
        return

    # checks section and assigns team
    if section == "Topaz" or (section == "Jade" and grade in [7, 8]):
        team = "BLUE BEARS"
    elif section == "Sapphire" or (section == "Jade" and grade == 9):
        team = "YELLOW TIGERS"
    elif section == "Jade" and grade == 10:
        team = "YELLOW TIGERS"
    elif section == "Emerald":
        team = "RED BULLDOGS"
    elif section == "Ruby":
        team = "GREEN HORNETS"
    else:
        result_div.innerHTML = "Section invalid."
        return

    result_div.innerHTML = f"Congratulations! You are ELIGIBLE for Intramurals!<br>Your Team: <b>{team}</b>"