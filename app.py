from flask import Flask, render_template, request, redirect, session
from atm.atm_machine import ATM

app = Flask(__name__)
app.secret_key = "atm_secret_key"

atm = ATM()

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        card = request.form["card"]
        pin = request.form["pin"]

        if atm.validate_user(card, pin):
            session["card"] = card
            return redirect("/dashboard")
        return "Invalid Card or PIN"

    return render_template("login.html")

@app.route("/dashboard")
def dashboard():
    if "card" not in session:
        return redirect("/")
    return render_template("dashboard.html")

@app.route("/withdraw", methods=["GET", "POST"])
def withdraw():
    if "card" not in session:
        return redirect("/")
    if request.method == "POST":
        amount = int(request.form["amount"])
        atm.withdraw(session["card"], amount)
        return redirect("/dashboard")
    return render_template("withdraw.html")

@app.route("/deposit", methods=["GET", "POST"])
def deposit():
    if "card" not in session:
        return redirect("/")
    if request.method == "POST":
        amount = int(request.form["amount"])
        atm.deposit(session["card"], amount)
        return redirect("/dashboard")
    return render_template("deposit.html")

@app.route("/balance")
def balance():
    if "card" not in session:
        return redirect("/")
    bal = atm.get_balance(session["card"])
    return render_template("balance.html", balance=bal)

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
