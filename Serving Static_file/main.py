from flask import Flask, render_template

App = Flask(__name__)

@App.route('/')
def love():
    return render_template('index.html')
App.run(port =8000,debug=True)