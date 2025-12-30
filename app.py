from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route('/', methods=['GET'])
def home():
    return render_template('index.html')

@app.route('/hasil', methods=['POST'])
def submit():
    name = request.form.get('name')
    message = request.form.get('message')

    # response = {
    #     "status": "success",
    #     "name_received": name,
    #     "message_received": message
    # }

    # return jsonify(response)
    
    return render_template('hasil.html', name=name, message=message)

if __name__ == "main":
    app.run(debug=True)
