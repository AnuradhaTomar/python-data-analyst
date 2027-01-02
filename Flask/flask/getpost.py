from flask import Flask, render_template, request

app = Flask(__name__)


@app.route('/')
def welcome():
    return "<html><H2>Welcome to my main page</H2></html>"

@app.route('/index', methods=['GET','POST'])
def index():
    if request.method=='POST':
        name = request.form['name']
        return f"hello! {name}"
    return render_template('form.html')
@app.route('/submit', methods=['GET','POST'])
def submit():
    if request.method=='POST':
        name = request.form['name']
        return f"hello! {name}"
    return render_template('form.html')
@app.route('/about')
def about():
    return render_template('about.html')

if __name__=="__main__":
    app.run(debug=True)