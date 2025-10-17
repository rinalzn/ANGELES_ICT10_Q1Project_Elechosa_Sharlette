from pyscript import document, display

def send_feedback(e):
        name = document.getElementById("name").value
        email = document.getElementById("email").value
        info = document.getElementById("info").value

        #in order to have one message only
        document.getElementById("thanks").innerHTML = ""

        #check if there is an empty answer
        if not name or not email or not info:
            display("Please fill out all fields before submitting.", target="thanks")
            return

        #if all are answered
        display("Thank you for your feedback! We’ll get back to you soon.", target="thanks")

