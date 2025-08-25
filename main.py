from flask import Flask,redirect,url_for,render_template,request

app=Flask(__name__)

@app.route('/')
def welcome():
    return render_template('index.html')

@app.route('/pass/<int:score>')
def success(score):
    res=0
    if score<50:
        res = 'FAIL'
    else:
        res = 'PASS'
    return render_template('results.html',result = res)

@app.route('/fail/<int:score>')
def fail(score):
    return "The Person failed with the mark of"+str(score)

@app.route('/results/<int:marks>')
def results(marks):
    result=''
    if marks<50:
        result = 'fail'
    else :
        result = 'success'
    return redirect(url_for(result,score=marks))
@app.route('/submit', methods=['POST','GET'])
def submit():
    total_score=0
    if request.method=='POST':
        SCIENCE=float(request.form['SCIENCE'])
        MATHS=float(request.form['MATHS'])
        C=float(request.form['C'])
        total_score=(SCIENCE+MATHS+C)/3
        res=""
        if total_score<50:
            res = 'fail'
        else:
            res = 'success'
        return redirect(url_for(res,score=total_score))



if __name__ == "__main__":
    app.run(debug=True)