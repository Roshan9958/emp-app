from flask import Flask, render_template, request, redirect # type: ignore
from flask_sqlalchemy import SQLAlchemy	 # type: ignore

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///employee.db"	

db = SQLAlchemy(app)
# app.app_context().push()

class Employee(db.Model):
    sno = db.Column(db.Integer, primary_key = True)
    name = db.Column(db.String(200), nullable = False)

    age = db.Column(db.Integer, nullable = False)	
    Mobile_number =db.Column(db.String(15), nullable = False)	
    email = db.Column(db.String(200), nullable = False) 
    # password= db.Column(db.String(200), nullable = False) 

    def __repr__(self):
        return f"{self.sno} - {self.name}" 

@app.route("/" ,methods=['GET','POST'])
def hello_world():
     if request.method=='POST':
         name = request.form['name']
         age = request.form['age']
         Mobile_number= request.form['Mobile_number']
         email = request.form['email']
        #  password = request.form['password']

         
         employee = Employee(name = name ,age=age ,Mobile_number=Mobile_number, email = email,) 
         db.session.add(employee)						
         db.session.commit()	
     allemployee=Employee.query.all()
    #  print(allemployee)
     return render_template("index.html",allemployee=allemployee)


@app.route("/delete/<int:sno>")
def delete(sno):
    employee = Employee.query.filter_by(sno=sno).first()
    db.session.delete(employee)
    db.session.commit()
    return redirect("/") 

@app.route("/update/<int:sno>",methods=['GET','POST'])
def update(sno):
    if request.method=='POST':
         name = request.form['name']
         age = request.form['age']
         Mobile_number= request.form['Mobile_number']
         email = request.form['email'] 
         employee = Employee.query.filter_by(sno=sno).first()
         employee.name = name
         employee.age = age
         employee.Mobile_number = Mobile_number
         employee.email = email
        #  db.session.add(employee)
         db.session.commit()
         return redirect("/")
    employee = Employee.query.filter_by(sno=sno).first()
    return render_template("update.html",employee=employee)
    

    

    



if __name__=="__main__":
    app.run(debug=True)


     
