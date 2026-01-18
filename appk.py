from  flask import Flask, request,render_template
import re
app=Flask(__name__)
@app.route('/')
def func():
    return render_template("home.html")

@app.route('/result',methods=["GET","POST"])
def regex_matcher():
    matches=None
    test=""
    regex=""
    if request.method=="POST":
        test=request.form.get("text")
        regex=request.form.get("pattern")
        try:
           

            pattern=re.compile(regex)
            matches=pattern.findall(test)
        except re.error:
            matches=[]
    return render_template("final.html",matches=matches)


if __name__ == "__main__":
    app.run(debug=True)
