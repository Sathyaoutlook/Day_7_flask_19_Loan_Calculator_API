from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/loan/calculate', methods=['POST'])
def calculate_emi():
    data = request.get_json()
    
    if not all(k in data for k in ['amount', 'interest', 'years']):
        return jsonify({"error": "Missing required fields: amount, interest, years"}), 400
    
    try:
        principal = float(data['amount'])
        annual_interest_rate = float(data['interest'])
        loan_tenure_years = int(data['years'])
        
        if principal <= 0 or annual_interest_rate < 0 or loan_tenure_years <= 0:
            return jsonify({"error": "All numeric fields must be positive values (interest can be zero)."}), 400

    except (ValueError, TypeError):
        return jsonify({"error": "Invalid input: amount and interest must be numeric, years must be an integer."}), 400

    monthly_interest_rate = (annual_interest_rate / 12) / 100
    number_of_payments = loan_tenure_years * 12

    if monthly_interest_rate == 0:
        emi = principal / number_of_payments
    else:
        emi = principal * monthly_interest_rate * (1 + monthly_interest_rate)**number_of_payments / ((1 + monthly_interest_rate)**number_of_payments - 1)
    
    return jsonify({"emi": round(emi, 2)})

if __name__ == '__main__':
    app.run(debug=True)