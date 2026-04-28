from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def register():
    message = ""
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')

        if name == "" or email == "":
            message = "All fields are required"
        else:
            message = "Registration Successful"

    return render_template('index.html', message=message)

if __name__ == '__main__':
    app.run(debug=True)