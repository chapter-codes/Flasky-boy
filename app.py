from flask import Flask, request, make_response
import json

app = Flask(__name__)


@app.route('/')
def index ():
    return 'welcome to my flask endpoint'

# url processors/ dynamic parameters
@app.route('/add/<int:num1>/<int:num2>')
def add (num1, num2):
    return f"{num1} + {num2} = {num1 + num2}"

# url parameters
@app.route('/url_params')
def handle_params ():
    required_params =['name', 'age']

    for param in required_params:
        if param not in request.args.keys() :
            return 'some parameters are missing'

    txt = "\nyou sent the following data:\n---------------------------"
    
    for key, value in request.args.items():
        txt += f'\n {key}: {value}\n---------------------------'

    return txt




# https method
@app.route('/register', methods=['GET', 'POST'])
def register ():

    if request.method == 'POST':
        response = make_response(json.dumps({
                    'success': True,
                    "message": "user sucessfully registerd with Post request"
                }))
        response.status_code = 201
        response.headers['Content-Type'] = 'application/json'
        
        return response 
    
    elif request.method == 'GET':
        return '\tsuccessfully registered with GET Method ', 201
    
    else : 
        return '\tyou will never see this message because only the specified methos reach this realm'



# 
if __name__ == '__main__' :
    app.run(host='0.0.0.0', port='8800', debug=True)
