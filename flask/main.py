from flask import Flask, render_template, request, redirect, url_for, session, flash, g
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash
from flask import jsonify
import csv

#app.config['secret_key'] = 'S\xe7\xf0H\xa8Q\x96\x9b\xa1I\xc7\xf3\xcc\xa2g\xa7\x0e\xb3\xfa=n\xf9\x87\xc5\x0e'# type: ignore
#app.secret_key = 'S\xe7\xf0H\xa8Q\x96\x9b\xa1I\xc7\xf3\xcc\xa2g\xa7\x0e\xb3\xfa=n\xf9\x87\xc5\x0e'  # type: ignore
app = Flask(__name__)
app.config['SECRET_KEY'] = 'S\xe7\xf0H\xa8Q\x96\x9b\xa1I\xc7\xf3\xcc\xa2g\xa7\x0e\xb3\xfa=n\xf9\x87\xc5\x0e'  # type: ignore


# 假设用户数据库存储了 password_hash


# 数据库连接管理
def get_db():
    if 'db' not in g:
        g.db = sqlite3.connect('data5.db')
        g.db.row_factory = sqlite3.Row
    return g.db
@app.teardown_appcontext
def close_db(exception):
    db = g.pop('db', None)
    if db is not None:
        db.close()


# 初始化数据库
def init_db():
    with app.app_context():
        db = get_db()
        cursor = db.cursor()
        #学生端
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS user (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE ,
            password TEXT,
            thername TEXT UNIQUE,
            thpasswd TEXT
        )       
        ''')
        db.commit()

        cursor.execute('''
            CREATE TABLE  IF NOT EXISTS student_score (
                student_id INTEGER PRIMARY KEY,
                student_name TEXT NOT NULL,
                student_class TEXT ,
                gender TEXT NOT NULL,
                student_phone INTEGER NOT NULL,
                student_bedroom INTEGER NOT NULL,
                student_age INTEGER NOT NULL,
                student_address TEXT NOT NULL
            )
        ''')
        db.commit()

        cursor.execute('''
        CREATE TABLE IF NOT EXISTS score (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            chinese INTEGER,
            math INTEGER,
            english INTEGER,
            major INTEGER
        )       
        ''')
        db.commit()


"""学生注册界面"""
def insert_user(username, password):
    
    try:
        db = get_db()
        cursor = db.cursor()
        cursor.execute("SELECT id FROM user WHERE username = ?", (username,))
        if cursor.fetchone() is not None:
            return False, "用户名已存在"
        hashed_password = generate_password_hash(password)
        cursor.execute("INSERT INTO user (username, password) VALUES (?, ?)", 
                      (username, hashed_password))
        db.commit()
        return True, "注册成功"
    except sqlite3.Error as e:
        db.rollback()
        return False, f"数据库错误: {str(e)}"
    finally:
        cursor.close()


"""教师注册界面"""
def insert_teacher(thername, thpassword):
    try:
        db = get_db()
        cursor = db.cursor()
        cursor.execute("SELECT id FROM user WHERE thername = ?", (thername,))
        if cursor.fetchone() is not None:
            return False, "用户名已存在"
        hashed_password = generate_password_hash(thpassword)
        cursor.execute("INSERT INTO user (thername,thpasswd) VALUES (?, ?)", 
                      (thername, hashed_password))
        db.commit()
        return True, "注册成功"
    except sqlite3.Error as e:
        db.rollback()
        return False, f"数据库错误: {str(e)}"
    finally:
        cursor.close()

"""老师登录界面判断"""
def check_teacher(thername, thpasswd):
    try:
        db = get_db()
        cursor = db.cursor()
        cursor.execute("SELECT * FROM user WHERE thername = ?", (thername,))
        user = cursor.fetchone()
    
        if not user:
            return False, "用户不存在"
        if not check_password_hash(user['thpasswd'], thpasswd):
            return False, "密码错误"
        return True, user
    except sqlite3.Error as e:
        return False, f"数据库错误: {str(e)}"
    finally:
        cursor.close()

""""学生登录界面判断"""
def check_user(username, password):
    try:
        db = get_db()
        cursor = db.cursor()
        cursor.execute("SELECT * FROM user WHERE username = ?", (username,))
        user = cursor.fetchone()
    
        if not user:
            return False, "用户不存在"
        if not check_password_hash(user['password'],password):
            return False, "密码错误"
        return True, user
    except sqlite3.Error as e:
        return False, f"数据库错误: {str(e)}"
    finally:
        cursor.close()



# 首页重定向到登录页面
@app.route('/')
@app.route('/in')
def in_():
    return render_template('in.html')
# def home():
#     return redirect(url_for('login'))

# 学生端注册页面
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
    
        if not username or not password:
            flash("用户名和密码不能为空", "error")
            return render_template('register.html')
        
        if len(password) < 8:
            flash("密码长度至少8位", "error")
            return render_template('register.html')
        #message 的作用主要是为了提供更详细的反馈信息。
        # 在实际开发中，仅仅知道操作是否成功（通过 success）是不够的，还需要知道具体发生了什么 告诉用户哪里出错
        success, message = insert_user(username, password)
        if success:
            flash("注册成功，请登录", "success")
            return redirect(url_for('login'))
        else:
            flash(message, "error")

            

    return render_template('register.html')

# 教师端注册页面
@app.route('/teacher_register', methods=['GET', 'POST'])
def teacher_register():
    if request.method == 'POST':
        thername = request.form.get('thername')
        thpassword = request.form.get('thpassword')
    
        if not thername or not thpassword:
            flash("用户名和密码不能为空", "error")
            return render_template('teacher_register.html')
        
        if len(thpassword) < 8:
            flash("密码长度至少8位", "error")
            return render_template('teacher_register.html')
        #message 的作用主要是为了提供更详细的反馈信息。
        # 在实际开发中，仅仅知道操作是否成功（通过 success）是不够的，还需要知道具体发生了什么 告诉用户哪里出错
        success, message = insert_teacher(thername, thpassword)
        if success:
            flash("注册成功，请登录", "success")
            return redirect(url_for('login'))
        else:
            flash(message, "error")
            return render_template('teacher_register.html')
    return render_template('teacher_register.html')



# 登录页面
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        # result 是常见的变量命名
        #status 通常是一个 布尔值（True 或 False），表示用户验证是否成功。
        #通过 session，服务器可以跟踪用户在多个请求中的状态（如登录状态、购物车信息等） 应该状态
        
        status, result = check_user(username, password)
        if status:
            session['username'] = result['username']
            print(f"{session['username']}登录成功 ")
            return redirect(url_for('index'))  # 登录成功后跳转到主页面
        else:
            flash(result, "error")

    return render_template('login.html')

# 主页面（需要登录后才能访问）
# 前段返回的是json数据，后端接收到数据后，将其插入数据库，并返回json数据给前段。 要修改格式

def insert_score(student_id, student_name, student_class, gender, 
                 student_phone, student_bedroom, student_age, student_address):
    try:
        with app.app_context():
            db = get_db()
            cursor = db.cursor()
            cursor.execute("""
                    INSERT INTO student_score (
                        student_id, student_name, student_class, gender,
                        student_phone, student_bedroom, student_age, student_address
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """, (student_id, student_name, student_class, gender,
                      student_phone, student_bedroom, student_age, student_address))
            db.commit()
            return True, "数据录入成功"
    except Exception as e:
        return False, f"数据库错误: {str(e)}"





# 学生信息录入路由
@app.route('/index', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        # 获取并转换表单数据
        student_id = request.form.get('student_id')
        student_name = request.form.get('name')
        student_class = request.form.get('student_class')
        gender = request.form.get('gender')
        student_phone = request.form.get('phone')
        student_bedroom = request.form.get('bedroom')
        student_age = int(request.form.get('age'))
        student_address = request.form.get('address')
        print("接收到的表单数据：")
        print(f"学号: {student_id}")
        print(f"姓名: {student_name}")
        print(f"班级: {student_class}")
        print(f"性别: {gender}")
        print(f"电话: {student_phone}")
        print(f"宿舍号: {student_bedroom}")
        print(f"年龄: {student_age}")
        print(f"地址: {student_address}")
        
        success, message = insert_score(
                    student_id, student_name, student_class, gender,
                    student_phone, student_bedroom, student_age, student_address
                )
        
        if success:
            flash("录入成功")
            return redirect(url_for('index'))
        else:
            flash("录入失败")

        
    return render_template('index.html')

################################################################################

def insert_teacher_score(id, name, chinese, math, english, major):
    """插入教师成绩数据（安全增强版）"""
    try:
        with app.app_context():
            db = get_db()
            cursor = db.cursor()

            # 验证输入数据
            try:
                id = int(id)
                chinese = int(chinese)
                math = int(math)
                english = int(english)
                major = int(major)
            except ValueError:
                return False, "输入数据类型错误"

            if id <= 0:
                return False, "ID必须为正整数"
            
            if not name.strip():
                return False, "姓名不能为空"

            # 验证成绩范围
            scores = {'语文': chinese, '数学': math, '英语': english, '专业课': major}
            for subject, score in scores.items():
                if not (0 <= score <= 100):
                    return False, f"{subject}成绩无效（应为0-100）"

            # 执行插入操作
            try:
                cursor.execute("""
                    INSERT INTO score 
                    (id, name, chinese, math, english, major)
                    VALUES (?, ?, ?, ?, ?, ?)
                """, (id, name, chinese, math, english, major))
                db.commit()
                return True, "数据录入成功"
            except sqlite3.IntegrityError as e:
                return False, f"数据库约束错误: {str(e)}"
            except sqlite3.Error as e:
                db.rollback()
                return False, f"数据库错误: {str(e)}"
            finally:
                cursor.close()

    except Exception as e:
        return False, f"意外错误: {str(e)}"


####################################################################################

#教师端输入成绩
@app.route('/teacher_score', methods=['GET', 'POST'])
def teacher_score():
    if request.method == 'POST':
        id = request.form.get('id')  # 保持字段名一致性
        name = request.form.get('name')
        chinese = request.form.get('chinese')
        math = request.form.get('math')
        english = request.form.get('english')
        major = request.form.get('major')

        print("接收到的表单数据：")
        print(f"学号: {id}")
        print(f"姓名: {name}")
        print(f"语文: {chinese}")
        print(f"数学: {math}")
        print(f"英语: {english}")
        print(f"专业: {major}")


        id = int(id)
        chinese = int(chinese)
        math = int(math)
        english = int(english)
        major = int(major)

        # 调试信息修正
        print(f"学号: {id}")
        print(f"语文成绩: {chinese}")  # 修正字段描述
        
        success, message = insert_teacher_score(
            id, name, chinese, math, english, major
        )
        
        if success:
            flash("录入成功")
            return redirect(url_for('teacher_score'))
        else:
            flash("录入失败")


    
    return render_template('teacher_score.html')


################################################################

#教师端显示学生成绩
@app.route('/teacher_score_register', methods=['GET',"POST"])
def teacher_score_register():
    db = get_db()
    cursor = db.cursor() 

    name = request.args.get('name')
    id = request.args.get('id')
    
    # 构建基础查询
    query = "SELECT * FROM score WHERE 1=1"
    params = []
    if name:
        query += " AND name LIKE ?"
        params.append('%' + name + '%')
    if id:
        query += " AND id LIKE ?"
        params.append('%' + id + '%')

    # 执行查询
    cursor.execute(query, params)
    score = cursor.fetchall()  # 获取查询结果

    if request.method == 'POST' and 'delete' in request.form:
        delete_id = request.form["delete_id"]
        cursor.execute("DELETE FROM score WHERE id = ?", (delete_id,))
        db.commit()
        flash("删除成功")
        return redirect(url_for('teacher_score_register'))
    
    # 将结果传递给模板
    return render_template('teacher_score_register.html', score=score)

    
#############################################################  



#前端排序学生成绩
@app.route('/order')
def order():
    conn =get_db()
    cursor = conn.cursor()
    order_by = request.args.get('order_by')
    query = "SELECT * FROM score where 1=1"
    params = []

    if order_by == 'chinese':
        query += " ORDER BY chinese DESC"
    elif order_by =='math':
        query += " ORDER BY math DESC"
    elif order_by == 'english':
        query += " ORDER BY english DESC"
    elif order_by =='major':
        query += " ORDER BY major DESC"

    cursor.execute(query, params)
    score = cursor.fetchall()
    return render_template("order.html", score=score)

#####################################################################################3
       
#前端显示数据 学生信息
@app.route('/teacher_index', methods=['GET'])
def teacher_index():
    db = get_db()
    cursor = db.cursor() 
    # 获取查询参数
    name = request.args.get('student_name')
    id = request.args.get('student_id')
    
    query = "SELECT * FROM student_score WHERE 1=1"
    params = []
    if name:
        query += " AND student_name LIKE ?"
        params.append('%' + name + '%')
    if id:
        query += " AND student_id LIKE ?"
        #params.append('%' + id + '%')
        params.append(id)
    
    cursor.execute(query, params)
    student_score = cursor.fetchall()
    return render_template("teacher_index.html", student_score=student_score)

#############################################################################################

#顺序很重要 先连接游标和数据库之后再是try try里面包含的是if except finally
#修改数据
@app.route('/updata', methods=['GET', 'POST'])
def updata():
    db = get_db()
    cursor = db.cursor()
    score = None
    scores = []  # 新增：初始化成绩列表

    try:
        if request.method == 'POST':
            # 从表单获取数据
            id = int(request.form['id'])
            name = request.form['name']
            chinese = int(request.form['chinese'])
            math = int(request.form['math'])
            english = int(request.form['english'])
            major = int(request.form['major'])

            # 执行更新
            cursor.execute("""
                UPDATE score
                SET name=?, chinese=?, math=?, english=?, major=?
                WHERE id=?
            """, (name, chinese, math, english, major, id))
            db.commit()  # 正确位置：在操作成功后立即提交
            flash("修改成功")
            return redirect(url_for('updata'))  # 重定向避免重复提交

        else:  # GET请求处理
            # 获取单个学生数据
            id = request.args.get('id')
            if id:
                cursor.execute("SELECT * FROM score WHERE id=?", (id,))
                score = cursor.fetchone()
            
            # 获取全部数据用于列表展示（新增关键代码）
            cursor.execute("SELECT * FROM score")
            scores = cursor.fetchall()

    except KeyError as e:
        flash(f"缺少必要参数: {str(e)}")
        db.rollback()
    except ValueError as e:
        flash(f"参数格式错误: {str(e)}")
        db.rollback()
    except Exception as e:
        flash(f"操作失败: {str(e)}")
        db.rollback()
    finally:
        # 仅关闭连接，不执行commit（关键修改）
        db.close()

    # 只在GET请求或提交失败时渲染模板
    return render_template('updata.html', 
                         score=score,
                         scores=scores)  # 传递成绩列表



####################################################################

################################################################

@app.route('/sele', methods=['GET'])
def sele():
    db = get_db()
    cursor = db.cursor()

    name = request.args.get('name')
    id = request.args.get('id')

    # 构建基础查询
    query = "SELECT * FROM score WHERE 1=1"
    params = []
    if name:
        query += " AND name LIKE ?"
        params.append('%' + name + '%')
    if id:
        query += " AND id LIKE ?"
        params.append('%' + id + '%')

    # 执行查询
    cursor.execute(query, params)
    score = cursor.fetchall()  # 获取查询结果

    # 将结果传递给模板
    return render_template('sele.html', score=score)
############################################################

################################################################

@app.route('/tercher_sele', methods=['GET'])
def tercher_sele():
    db = get_db()
    cursor = db.cursor()

    name = request.args.get('student_name')
    student_id = request.args.get('student_id')

    query = "SELECT * FROM score WHERE 1=1"
    params = []
    if name:
        query += " AND name LIKE ?"
        params.append('%' + name + '%')
    if student_id:
        query += " AND id LIKE ?"
        params.append('%' + student_id + '%')

    try:
        cursor.execute(query, params)
        student_score = cursor.fetchall()
    except Exception as e:
        print(f"Database error: {e}")
        student_score = []

    return render_template('tercher_sele.html', student_score=student_score)

############################################################

# 成绩图像展示
@app.route('/score_chart')
def score_chart():
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT chinese, math, english, major FROM score")
    # 获取所有结果
    scores = cursor.fetchall()
    db.close()

    # 计算每个学生的总分
    total_scores = [sum([score[col] for col in score.keys()]) for score in scores]

    # 将总分数据写入 CSV 文件
    csv_file_path = 'student_total_scores.csv'
    with open(csv_file_path, 'w', newline='') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(['Student', 'Total Score'])  # 写入表头
        for i, total_score in enumerate(total_scores):
            writer.writerow([f'Student {i + 1}', total_score])

    return render_template('score_chart.html', score=scores)

    
#############################################################  
# 登出
@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

if __name__ == '__main__':
    init_db()
    app.run(debug=True)