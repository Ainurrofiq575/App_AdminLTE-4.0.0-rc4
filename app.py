from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def dashboard():
    return render_template('dashboard.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/data_pengguna')
def data_pengguna():
    users = [
        {"id": 1, "nama": "Ainur Rofiq", "email": "ainur@example.com", "role": "Admin"},
        {"id": 2, "nama": "Rizky Pratama", "email": "rizky@example.com", "role": "Editor"},
        {"id": 3, "nama": "Siti Aisyah", "email": "aisyah@example.com", "role": "Viewer"}
    ]
    return render_template('data_pengguna.html', users=users)

if __name__ == "__main__":
    app.run(debug=True)
