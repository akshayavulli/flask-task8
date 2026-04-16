from flask import Flask, render_template, request
from repository.payment_repository import process_payment

app = Flask(__name__)

# Home page
@app.route('/')
def home():
    return render_template('payment.html')

# Payment processing
@app.route('/pay', methods=['POST'])
def pay():
    user_id = request.form['user_id']
    merchant_id = request.form['merchant_id']
    amount = float(request.form['amount'])

    result = process_payment(user_id, merchant_id, amount)
    return result

if __name__ == '__main__':
    app.run(debug=True)