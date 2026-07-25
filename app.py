# importing important modules from flask library
from flask import Flask , render_template , request , redirect , url_for
from flask_sqlalchemy import SQLAlchemy

# initializing flask app
app = Flask(__name__)

#  Database configuration Sqllite database file ka path de rahe hein
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///todo.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# SQLALchemy Instance/object create kr rhy hein jo flask ko database sy connect kryga
db= SQLAlchemy(app)

# ye task define krti hai ke database mein 'task' table ka structure kesy hoga
class Task(db.Model):
    id=db.Column(db.Integer , primary_key = True) # har task ki unique id ( auto increment)
    title = db.Column(db.String(200) , nullable = False)

# Database tables create krna
with app.app_context():
    db.create_all()

 # ROUTES (URL HANDLERS)
 # Route 1 Home page (fetch and display tasks)
@app.route("/")
def home():
    tasks = Task.query.all() # fetching tasks from database
    # tasks ko html template mein bhej rhy hein render hony k liya
    return render_template("index.html" , tasks = tasks)
 # Route 2 : Add new task - handle form submission
@app.route("/add" , methods=["POST"])
def add_task():
    # HTML form ka input box ( jis ka name=task hai) sy text nikl rhy hein
    task_title = request.form.get("task")
    if task_title:
        new_task = Task(title=task_title) # createing new object for class task
        db.session.add(new_task) # adding new task in database session
        db.session.commit() #saving the changes
# user ko wapis homepage par bhej diya
    return redirect(url_for("home"))
# Route 3 : delete task - delete by unique id
@app.route("/delete/<int:task_id>")
def delete_task(task_id):
    task_to_delete = Task.query.get_or_404(task_id) # finding tasks to delete from database
    db.session.delete(task_to_delete) #deleting task from database session
    db.session.commit() #save changes permanentally in Database
    return redirect(url_for("home")) # redirecting to home page
if __name__ == "__main__": #running flask server
    app.run(debug=True)
