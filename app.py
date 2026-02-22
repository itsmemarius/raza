from flask import Flask, request, render_template

app = Flask(__name__)

@app.route('/')
def index():
    name = request.args.get("name", "Guest User")
    source = request.args.get("utm_source", "anonymous")
    term = request.args.get("utm_term", "anonymous")
    list = [source, term]
    return render_template('index.html', name=name, params=list)

@app.route('/greet/<string:name>')
def helloUser(name):
    return f"Hello {name}" 

@app.route('/profile')
def renderProfile():
    name = 'Marius'
    lista = ['facebook', 'google']
    return render_template('profile.html',  name=name, params=lista)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)