from flask import Flask, render_template, request, flash

app = Flask(__name__)
app.secret_key = "ta_cle_secrete_ici"

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/projets")
def projets():
    return render_template("projets.html")

@app.route("/certifications")
def certifications():
    return render_template("certifications.html")

@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        nom = request.form["nom"]
        email = request.form["email"]
        message = request.form["message"]
        # Ici tu peux ajouter l'envoi d'email (optionnel)
        flash("Message envoyé avec succès !", "success")
    return render_template("contact.html")

if __name__ == "__main__":
    app.run(debug=True)