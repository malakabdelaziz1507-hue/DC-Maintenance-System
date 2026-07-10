from flask import Flask, render_template, request, redirect

app = Flask(__name__)

# بيانات تجريبية للبلاغات
tasks_list = [
    {
        "id": "DC-001",
        "unit": "P374",
        "department": "نقاش",
        "issue": "أعمال نقاشة"
    },
    {
        "id": "DC-002",
        "unit": "P374",
        "department": "تكييف",
        "issue": "فحص عطل تكييف"
    }
]


# الصفحة الرئيسية
@app.route('/')
def home():
    return render_template("index.html")


# تسجيل الدخول
@app.route('/login', methods=['POST'])
def login():

    username = request.form['username'].strip()
    password = request.form['password'].strip()

    if username == "admin" and password == "1234":
        return redirect("/dashboard")
    else:
        return """
        <h2>Login Failed</h2>
        <a href="/">Back</a>
        """


# Dashboard
@app.route('/dashboard')
def dashboard():

    return render_template(
        "dashboard.html",
        open_tasks=len(tasks_list),
        high_priority=5,
        dlp_cases=2,
        completed=0
    )


# صفحة البلاغات
@app.route('/tasks')
def tasks():

    return render_template(
        "task.html",
        tasks=tasks_list
    )


# إضافة بلاغ جديد
@app.route('/add_task', methods=['POST'])
def add_task():

    task_id = request.form['task_id']
    unit = request.form['unit']
    department = request.form['department']
    issue = request.form['issue']

    new_task = {
        "id": task_id,
        "unit": unit,
        "department": department,
        "issue": issue
    }

    tasks_list.append(new_task)

    return redirect("/tasks")


# صفحة المعاينة
@app.route('/inspection')
def inspection():

    return render_template("inspection.html")


# حفظ المعاينة
@app.route('/save_inspection', methods=['POST'])
def save_inspection():

    task_id = request.form['task_id']
    unit = request.form['unit']
    technician = request.form['technician']
    issue = request.form['issue']
    diagnosis = request.form['diagnosis']
    materials = request.form['materials']
    status = request.form['status']

    return f"""
    <!DOCTYPE html>

    <html lang="ar">

    <head>
        <meta charset="UTF-8">
        <title>Inspection Saved</title>

        <style>

        body{{
            font-family:Arial;
            text-align:center;
            padding:40px;
            background:#f4f7fa;
        }}

        .box{{
            width:600px;
            margin:auto;
            background:white;
            padding:30px;
            border-radius:15px;
            box-shadow:0 0 10px rgba(0,0,0,.2);
        }}

        a{{
            text-decoration:none;
        }}

        button{{
            padding:10px 25px;
            background:#007bff;
            color:white;
            border:none;
            border-radius:8px;
            cursor:pointer;
        }}

        </style>

    </head>

    <body>

        <div class="box">

        <h2>Inspection Saved Successfully</h2>

        <hr>

        <p><b>Task ID :</b> {task_id}</p>

        <p><b>Unit :</b> {unit}</p>

        <p><b>Technician :</b> {technician}</p>

        <p><b>Issue :</b> {issue}</p>

        <p><b>Diagnosis :</b> {diagnosis}</p>

        <p><b>Materials :</b> {materials}</p>

        <p><b>Status :</b> {status}</p>

        <br>

        <a href="/dashboard">
            <button>Back To Dashboard</button>
        </a>

        </div>

    </body>

    </html>

    """


# تشغيل المشروع
if __name__ == "__main__":
    app.run(debug=True)
    tasks_list = []


@app.route('/tasks')
def tasks():

    return render_template(
        "tasks.html",
        tasks=tasks_list
    )


@app.route('/add_task', methods=['POST'])
def add_task():

    new_task = {

        "id": request.form['task_id'],
        "unit": request.form['unit'],
        "department": request.form['department'],
        "issue": request.form['issue'],
        "status": request.form['status']

    }

    tasks_list.append(new_task)

    return redirect('/tasks')