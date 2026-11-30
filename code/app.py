from flask import Flask, render_template, request, redirect, url_for, session, flash, abort
import sqlite3, os, secrets
from pathlib import Path
from functools import wraps
from werkzeug.security import generate_password_hash, check_password_hash
app=Flask(__name__)
app.secret_key=os.environ.get('SECRET_KEY',secrets.token_hex(32))
DB=Path(__file__).with_name('campusfix.db')
CATEGORIES=['Wi-Fi','Electricity','Water','Furniture','Cleanliness','Other']
STATES=['Open','In Progress','Resolved']
def connect():
    db=sqlite3.connect(DB); db.row_factory=sqlite3.Row; db.execute('PRAGMA foreign_keys=ON'); return db
def init_db():
    with connect() as db:
        db.executescript('''CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY,name TEXT NOT NULL,email TEXT UNIQUE NOT NULL,password TEXT NOT NULL,role TEXT NOT NULL DEFAULT 'student'); CREATE TABLE IF NOT EXISTS complaints(id INTEGER PRIMARY KEY,user_id INTEGER NOT NULL REFERENCES users(id),title TEXT NOT NULL,category TEXT NOT NULL,location TEXT NOT NULL,description TEXT NOT NULL,status TEXT NOT NULL DEFAULT 'Open',created TEXT DEFAULT CURRENT_TIMESTAMP,updated TEXT DEFAULT CURRENT_TIMESTAMP);''')
        for name,email,password,role in [('Campus Admin','admin@campusfix.demo','Admin123!','admin'),('Demo Student','student@campusfix.demo','Student123!','student')]:
            if not db.execute('SELECT id FROM users WHERE email=?',(email,)).fetchone(): db.execute('INSERT INTO users(name,email,password,role) VALUES(?,?,?,?)',(name,email,generate_password_hash(password),role))
@app.before_request
def csrf():
    if 'csrf' not in session: session['csrf']=secrets.token_hex(24)
    if request.method=='POST' and not secrets.compare_digest(request.form.get('csrf',''),session['csrf']): abort(400)
def required(role=None):
    def decorator(fn):
        @wraps(fn)
        def wrapped(*a,**kw):
            if not session.get('uid'): return redirect(url_for('login'))
            if role and session.get('role')!=role: abort(403)
            return fn(*a,**kw)
        return wrapped
    return decorator
@app.route('/')
def home(): return redirect(url_for('dashboard' if session.get('uid') else 'login'))
@app.route('/login',methods=['GET','POST'])
def login():
    if request.method=='POST':
        with connect() as db: user=db.execute('SELECT * FROM users WHERE email=?',(request.form.get('email','').strip().lower(),)).fetchone()
        if user and check_password_hash(user['password'],request.form.get('password','')):
            session.clear(); session.update(uid=user['id'],name=user['name'],role=user['role']); return redirect(url_for('dashboard'))
        flash('Invalid email or password.')
    return render_template('auth.html',register=False)
@app.route('/register',methods=['GET','POST'])
def register():
    if request.method=='POST':
        name=request.form.get('name','').strip(); email=request.form.get('email','').strip().lower(); pw=request.form.get('password','')
        if not name or len(name)>100 or '@' not in email or len(email)>150 or not 8<=len(pw)<=128: flash('Enter a valid name, email and password of 8–128 characters.')
        else:
            try:
                with connect() as db: db.execute('INSERT INTO users(name,email,password) VALUES(?,?,?)',(name,email,generate_password_hash(pw)))
                flash('Account created. Please sign in.'); return redirect(url_for('login'))
            except sqlite3.IntegrityError: flash('Email already registered.')
    return render_template('auth.html',register=True)
@app.post('/logout')
def logout(): session.clear(); return redirect(url_for('login'))
@app.route('/dashboard')
@required()
def dashboard():
    admin=session['role']=='admin'; status=request.args.get('status',''); category=request.args.get('category',''); q=request.args.get('q','').strip()
    where=[]; params=[]
    if not admin: where.append('c.user_id=?'); params.append(session['uid'])
    base=' FROM complaints c JOIN users u ON c.user_id=u.id'; scope=' WHERE '+' AND '.join(where) if where else ''
    with connect() as db:
        stats={s:0 for s in STATES}; stats.update({r['status']:r['n'] for r in db.execute('SELECT c.status, count(*) n'+base+scope+' GROUP BY c.status',params)})
        cats=list(db.execute('SELECT c.category,count(*) n'+base+scope+' GROUP BY c.category ORDER BY n DESC',params))
        if status in STATES: where.append('c.status=?'); params.append(status)
        if category in CATEGORIES: where.append('c.category=?'); params.append(category)
        if q: where.append('(c.title LIKE ? OR c.location LIKE ? OR c.description LIKE ?)'); params.extend(['%'+q+'%']*3)
        rows=db.execute('SELECT c.*,u.name AS student'+base+(' WHERE '+' AND '.join(where) if where else '')+' ORDER BY c.id DESC',params).fetchall()
    return render_template('dashboard.html',admin=admin,stats=stats,cats=cats,rows=rows,states=STATES,categories=CATEGORIES,status=status,category=category,q=q)
@app.post('/complaints')
@required('student')
def create():
    title=request.form.get('title','').strip(); category=request.form.get('category',''); location=request.form.get('location','').strip(); desc=request.form.get('description','').strip()
    if not (1<=len(title)<=120 and category in CATEGORIES and 1<=len(location)<=120 and 1<=len(desc)<=2000): flash('Please complete all fields correctly.')
    else:
        with connect() as db: db.execute('INSERT INTO complaints(user_id,title,category,location,description) VALUES(?,?,?,?,?)',(session['uid'],title,category,location,desc))
        flash('Complaint submitted successfully.')
    return redirect(url_for('dashboard'))
@app.post('/complaints/<int:cid>/status')
@required('admin')
def update(cid):
    status=request.form.get('status','')
    if status not in STATES: abort(400)
    with connect() as db:
        if not db.execute('UPDATE complaints SET status=?,updated=CURRENT_TIMESTAMP WHERE id=?',(status,cid)).rowcount: abort(404)
    flash('Complaint status updated.'); return redirect(url_for('dashboard'))
init_db()
if __name__=='__main__': app.run(host='127.0.0.1',port=5000)
