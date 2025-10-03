from flask import Flask,render_template,request
'''
It Creates an instance of the Flask class.
Which will be your WSGI(Web Server GateWay Interface) application.
'''
# WSGI Application
app = Flask(__name__)

@app.route("/")
def welcome():
    return "<html><h1>Welcome to the flask course</h1></html>"
    
@app.route("/index",methods=['GET'])
def index():
    return render_template('index.html')
    
@app.route("/about")
def about():
    return render_template('about.html')
    
@app.route("/form",methods=['GET', 'POST'])
def form():
    if request.method == 'POST':
        # pass
        name = request.form['name']
        return f"Hello {name}, your form has been submitted successfully!"
    return render_template('form.html')
    
    
@app.route("/submit",methods=['GET', 'POST'])
def submit():
    if request.method == 'POST':
        # pass
        name = request.form['name']
        return f"Hello {name}, your form has been submitted successfully!"
    return render_template('form.html')
    
if __name__ == '__main__':
    app.run(debug = True)