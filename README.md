import tkinter as tk
from tkinter import messagebox


jobs = [
    ["ABC Manufacturing", "Machine Operator", "Coimbatore"],
    ["Bright Engineering", "Electrician", "Tiruppur"],
    ["Tech Solutions", "Python Developer", "Bengaluru"]
]


def view_jobs():
    job_window = tk.Toplevel(root)
    job_window.title("Available Jobs")
    job_window.geometry("500x400")

    tk.Label(
        job_window,
        text="Available Job Opportunities",
        font=("Arial", 16, "bold")
    ).pack(pady=10)

    for job in jobs:
        job_text = (
            "Company: " + job[0] +
            "\nJob Role: " + job[1] +
            "\nLocation: " + job[2]
        )

        frame = tk.Frame(
            job_window,
            bd=2,
            relief="groove",
            padx=10,
            pady=10
        )
        frame.pack(fill="x", padx=15, pady=8)

        tk.Label(
            frame,
            text=job_text,
            justify="left"
        ).pack(side="left")

        tk.Button(
            frame,
            text="Apply",
            command=lambda role=job[1]: apply_job(role)
        ).pack(side="right")


def apply_job(role):
    messagebox.showinfo(
        "Application",
        "Application submitted for " + role
    )


def post_job():
    company = company_entry.get()
    role = role_entry.get()
    location = location_entry.get()

    if company == "" or role == "" or location == "":
        messagebox.showwarning(
            "Warning",
            "Please fill all the details"
        )
    else:
        jobs.append([company, role, location])

        messagebox.showinfo(
            "Success",
            "Job posted successfully"
        )

        company_entry.delete(0, tk.END)
        role_entry.delete(0, tk.END)
        location_entry.delete(0, tk.END)


def about_project():
    messagebox.showinfo(
        "About Project",
        "Industry Connect is a Python-based application "
        "that connects industries with skilled workers. "
        "It helps reduce manpower shortage and supports SDG 9."
    )


root = tk.Tk()
root.title("Industry Connect")
root.geometry("650x500")
root.configure(bg="#eaf2f8")


title = tk.Label(
    root,
    text="INDUSTRY CONNECT",
    font=("Arial", 24, "bold"),
    bg="#123c69",
    fg="white",
    padx=20,
    pady=20
)
title.pack(fill="x")


subtitle = tk.Label(
    root,
    text="Connecting Industries with Skilled Workers",
    font=("Arial", 13),
    bg="#eaf2f8"
)
subtitle.pack(pady=15)


tk.Button(
    root,
    text="View Available Jobs",
    width=25,
    command=view_jobs
).pack(pady=8)


tk.Label(
    root,
    text="Post a New Job Vacancy",
    font=("Arial", 16, "bold"),
    bg="#eaf2f8"
).pack(pady=15)


tk.Label(root, text="Company Name", bg="#eaf2f8").pack()
company_entry = tk.Entry(root, width=40)
company_entry.pack(pady=5)


tk.Label(root, text="Job Role", bg="#eaf2f8").pack()
role_entry = tk.Entry(root, width=40)
role_entry.pack(pady=5)


tk.Label(root, text="Location", bg="#eaf2f8").pack()
location_entry = tk.Entry(root, width=40)
location_entry.pack(pady=5)


tk.Button(
    root,
    text="Post Job",
    width=25,
    command=post_job
).pack(pady=12)


tk.Button(
    root,
    text="About Project",
    width=25,
    command=about_project
).pack(pady=8)



