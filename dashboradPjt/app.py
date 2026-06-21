from flask import Flask ,render_template, session, redirect
from bp.memo.routes import memo_bp

app = Flask(__name__)

app.secret_key = 'dashboard_secret_key'

app.register_blueprint(memo_bp)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/test_login')
def test_login():

    session['signedId'] = 'test'
    return redirect('/')

@app.route('/app/memo')
def memo_home():
    return render_template('apps/memo.html')

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0")