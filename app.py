from flask import Flask, request

app = Flask(__name__)

records = []

@app.route('/')
def home():
    return "Backend is running"

@app.route('/add-record', methods=['POST'])
def add_record():
    data = request.json

    if data is None:
        return "No data received"

    amount = data.get("amount")
    type_value = data.get("type")
    category = data.get("category")

    if amount is None or type_value is None:
        return "Amount and type are required"

    #create record
    record = {
        "amount": amount,
        "type": type_value,
        "category": category
    }

    #add to list
    records.append(record)

    return "Record added"

#get all records
@app.route('/records', methods=['GET'])
def get_records():
    return {"records": records}

#summary of income and expense
@app.route('/summary', methods=['GET'])
def summary():
    total_income = 0
    total_expense = 0

    #simple loop
    for r in records:
        if r["type"] == "income":
            total_income = total_income + r["amount"]
        elif r["type"] == "expense":
            total_expense = total_expense + r["amount"]

    net_balance = total_income - total_expense

    return {
        "income": total_income,
        "expense": total_expense,
        "balance": net_balance
    }

if __name__ == '__main__':
    app.run(debug=True)