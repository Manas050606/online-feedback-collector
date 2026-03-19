import sqlite3
import io
import csv
from typing import Optional
from fastapi import FastAPI, Request, Form, Response, Cookie
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import JSONResponse, RedirectResponse

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

@app.get("/")
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/submit-feedback")
async def submit_feedback(
    name: str = Form(...),
    email: str = Form(...),
    rating: int = Form(...),
    comments: str = Form(...)
):
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()
    
    cursor.execute(
        "insert into feedback (name, email, rating, comments) values (?, ?, ?, ?)",
        (name, email, rating, comments)
    )
    
    conn.commit()
    conn.close()
    
    return JSONResponse(content={"message": "Feedback submitted successfully"}, status_code=200)

@app.get("/login")
async def login_page(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})

@app.post("/login")
async def login_submit(
    request: Request,
    username: str = Form(...),
    password: str = Form(...)
):
    if username == "admin" and password == "admin123":
        response = RedirectResponse(url="/admin-dashboard", status_code=303)
        response.set_cookie(key="admin_auth", value="true")
        return response
    return templates.TemplateResponse("login.html", {"request": request, "error": "invalid credentials"})

@app.get("/logout")
async def logout():
    response = RedirectResponse(url="/login", status_code=303)
    response.delete_cookie(key="admin_auth")
    return response

@app.get("/admin-dashboard")
async def admin_dashboard(request: Request, admin_auth: Optional[str] = Cookie(None)):
    if not admin_auth:
        return RedirectResponse(url="/login", status_code=303)
        
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    cursor.execute("select * from feedback")
    feedback_data = cursor.fetchall()
    
    cursor.execute("select count(*) from feedback")
    total_feedback = cursor.fetchone()[0]
    
    cursor.execute("select avg(rating) from feedback")
    avg_rating = cursor.fetchone()[0]
    
    if avg_rating is None:
        avg_rating = 0
    else:
        avg_rating = round(avg_rating, 1)

    cursor.execute("select rating, count(rating) from feedback group by rating order by rating")
    rating_counts = dict(cursor.fetchall())
    chart_data = [rating_counts.get(i, 0) for i in range(1, 6)]
        
    conn.close()
    
    return templates.TemplateResponse("admin.html", {
        "request": request,
        "feedback_data": feedback_data,
        "total_feedback": total_feedback,
        "avg_rating": avg_rating,
        "chart_data": chart_data
    })

@app.get("/export-csv")
async def export_csv(admin_auth: Optional[str] = Cookie(None)):
    if not admin_auth:
        return RedirectResponse(url="/login", status_code=303)
        
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    cursor.execute("select * from feedback")
    data = cursor.fetchall()
    conn.close()
    
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["ID", "Name", "Email", "Rating", "Comments", "Date"])
    
    for row in data:
        writer.writerow([row["id"], row["name"], row["email"], row["rating"], row["comments"], row["date_submitted"]])
        
    return Response(
        content=output.getvalue(),
        media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=feedback_data.csv"}
    )

@app.get("/api/feedback")
async def api_get_feedback(admin_auth: Optional[str] = Cookie(None)):
    if not admin_auth:
        return JSONResponse(content={"error": "unauthorized"}, status_code=401)
        
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    cursor.execute("select * from feedback")
    data = [dict(row) for row in cursor.fetchall()]
    conn.close()
    
    return JSONResponse(content=data)