# 🌐 NetScope – Dockerized Django IP Viewer

NetScope is a simple web application built using Django that displays a user's IP address (IPv4/IPv6) with a clean UI and dark/light theme toggle. The app is containerized using Docker for easy deployment.

---

## 🚀 Features

* 🌍 Displays client IP address
* 🔄 Detects IPv4 / IPv6
* ❌ Shows "Not detected" if unavailable
* 🎨 Clean UI with navbar
* 🌗 Dark / Light mode toggle
* 🐳 Fully Dockerized

---

## 🖥️ System Info

* OS: Ubuntu 24.04.4 LTS (Noble)
* Python: 3.12
* Framework: Django
* Containerization: Docker

---

## 📦 Project Structure

```
siteForDocker/
│
├── core/
├── siteForDocker/
├── manage.py
├── requirements.txt
├── Dockerfile
└── .gitignore
```

---

## ⚙️ Setup Instructions (Local)

### 1. Clone the repository

```
git clone https://github.com/<your-username>/netscope-django-docker.git
cd netscope-django-docker
```

### 2. Create virtual environment

```
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```
pip install -r requirements.txt
```

### 4. Run server

```
python manage.py runserver
```

Visit:

```
http://127.0.0.1:8000
```

---

## 🐳 Docker Setup

### 1. Build image

```
docker build -t netscope-app .
```

### 2. Run container

```
docker run -p 8000:8000 netscope-app
```

Visit:

```
http://localhost:8000
```

---

## ⚠️ Notes

* Inside Docker, IP may appear as:

  ```
  172.x.x.x
  ```

  due to internal container networking.

* Only one of IPv4 or IPv6 is typically detected per request.

---

## ❗ Common Issues & Fixes

### 🔹 Permission denied (Docker)

```
sudo usermod -aG docker $USER
newgrp docker
```

---

### 🔹 Django version mismatch

* Ensure Python version matches Django requirements
* Example:

  * Django 6 → Python 3.12+

---

### 🔹 Unapplied migrations

```
python manage.py migrate
```

---

## 🚀 Future Improvements

* Show public IP using external API
* Add request header viewer
* Use Gunicorn + Nginx for production
* Deploy to cloud (Render / Railway)

---

## 📄 License

This project is for educational purposes.

---

## 🙌 Author

Shoubhik Bhattacharjee
