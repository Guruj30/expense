from flask import Flask, render_template, request, redirect

app = Flask(__name__)
expenses = []


@app.route("/")
def home():
    total = sum(float(expense["amount"]) for expense in expenses)
    return render_template("index.html", expenses=expenses, total=total)


@app.route("/add", methods=["POST"])
def add_expense():
    title = request.form["title"]
    amount = request.form["amount"]
    category = request.form["category"]

    expenses.append({"title": title, "amount": amount, "category": category})

    return redirect("/")


@app.route("/delete/<int:index>")
def delete_expense(index):
    if 0 <= index < len(expenses):
        expenses.pop(index)
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)
