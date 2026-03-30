from flask import Flask, render_template, request, redirect

app = Flask(__name__)

inventory = {}

@app.route('/')
def index():
    return render_template('index.html', inventory=inventory)

@app.route('/add', methods=['POST'])
def add():
    name = request.form['name']
    quantity = int(request.form['quantity'])
    inventory[name] = quantity
    return redirect('/')

@app.route('/delete/<name>')
def delete(name):
    if name in inventory:
        del inventory[name]
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)