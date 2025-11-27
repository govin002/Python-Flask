from flask import Flask,render_template,request,redirect,url_for
import sqlite3

app = Flask(__name__)
Db_name="enquiries.db"

def init_db():
  conn=sqlite3.connect(Db_name)
  cursor =  conn.cursor()

  cursor.execute('''
     create table if not exists enquiries(
                 id integer PRIMARY KEY AUTOINCREMENT,
                 fname TEXT not null,
                 mname TEXT ,
                 lname TEXT not null,
                 email TEXT not null,
                 message TEXT not null
                 )
 ''')
  conn.commit()
  conn.close()

init_db()




@app.route("/")
def home():
   return  render_template("index.html")

@app.route("/about")
def about():
  return render_template("about.html")

@app.route("/contact")
def contact():
  
  return render_template("contact.html")


@app.route('/submit',methods=['POST'])

def submit():
  fname=request.form.get('fname')
  mname=request.form.get('mname')
  lname = request.form.get('lname')
  email= request.form.get('email')
  message= request.form.get('message')
 
  conn= sqlite3.connect(Db_name)
  cursor = conn.cursor()
  cursor.execute('''
      insert into enquiries(fname,mname,lname,email,message)
      values(?,?,?,?,?)
     ''',(fname,mname,lname,email,message)) 
  conn.commit()
  conn.close()
  return redirect(url_for('home'))

if __name__ == "__main__":
  

  app.run(debug=True)