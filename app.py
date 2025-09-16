from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/gugudan')
def gugudan_form():
    return render_template('gugudan.html')

@app.route('/gugudan_result', methods=['POST'])
def gugudan_result():
    dan = int(request.form['dan'])
    results = [f"{dan} x {i} = {dan * i}" for i in range(1, 10)]
    return render_template('gugudan_result.html', dan=dan, results=results)

@app.route('/calculator')
def calculator_form():
    return render_template('calculator.html')

@app.route('/calculate', methods=['POST'])
def calculate():
    try:
        num1 = float(request.form['num1'])
        num2 = float(request.form['num2'])
        operator = request.form['operator']

        result = None
        error_message = None # 오류 메시지 변수 추가

        if operator == '+':
            result = num1 + num2
        elif operator == '-':
            result = num1 - num2
        elif operator == '*':
            result = num1 * num2
        elif operator == '/':
            if num2 == 0:
                error_message = "0으로 나눌 수 없습니다." # 오류 메시지 할당
            else:
                result = num1 / num2

        return render_template('calculator_result.html', num1=num1, num2=num2, operator=operator, result=result, error_message=error_message)
    except ValueError:
        return render_template('calculator_result.html', error_message="잘못된 입력입니다. 숫자를 입력해주세요.")
    except Exception as e:
        return render_template('calculator_result.html', error_message=f"오류가 발생했습니다: {e}")

if __name__ == '__main__':
    app.run(debug=True)