from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def calculator():
    if 'expression' in request.args:
        try:
            result = eval(request.args['expression'])
            return f'<h1>{result}</h1>'
        except ZeroDivisionError:
            return '<h1>Error: division by zero</h1>'
    else:
        return '''
            <h1>Calculator</h1>
            <form method="get">
                <input name="expression" />
                <input type="submit" value="Calculate" style="font-size: 24px; padding: 10px 20px;" />
            </form>
        '''

if __name__ == '__main__':
    app.run()