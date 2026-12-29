from flask import Flask, render_template,request, redirect , url_for
app = Flask(__name__)

@app.route('/')
def order():
    return render_template('order.html')

@app.route('/submit', methods=['POST'])
def submit():

    product_name = request.form.get('product_name')
    price = request.form.get('price')
    quantity = request.form.get('quantity')
    total = int(float(price) * int(quantity))

    return render_template(
        'result.html',
        product_name=product_name,
        price=price,
        quantity=quantity,
        total=total
    )

if __name__=='__main__':
    app.run(debug=True)
