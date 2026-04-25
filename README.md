# 🐳 Docker Learning Hub (Build • Break • Debug)

## 🚀 Overview

This repository documents my **hands-on Docker learning journey** — from initial setup to building real multi-container applications.

Unlike tutorial-based learning, this project focuses on:

> solving real problems, debugging failures, and understanding how Docker works in actual development workflows.

---

# 🌐 Live Documentation

To make learning more interactive, I built a **mini documentation website**:

* ⚙️ Docker Commands (Visual):
  👉 https://docker-learning-hub-by-abhoy.netlify.app/commands.html

* 📘 Comprehensive Notes:
  👉 https://docker-learning-hub-by-abhoy.netlify.app/notes.html

* 🚀 My Learning Journey:
  👉 https://docker-learning-hub-by-abhoy.netlify.app/journey.html

---

# 🧠 Learning Philosophy

```text
Learn → Build → Break → Debug → Understand → Document
```

---

# 📚 Concepts Covered

## 🔹 1. Docker Fundamentals

* Images vs Containers
* Dockerfile
* Build vs Run
* Layer caching

---

## 🔹 2. System Setup

* Docker Desktop installation
* WSL2 + Ubuntu configuration
* Fixing permission & admin issues

---

## 🔹 3. First Containerized App (Node.js)

* Built a simple HTTP server
* Containerized using Dockerfile
* Exposed using port mapping

---

## 🔹 4. Core Docker Workflow

```text
Code → Dockerfile → Build → Image → Container → Run
```

---

## 🔹 5. Debugging Fundamentals

### Commands:

```bash
docker ps
docker ps -a
docker logs <container>
docker exec -it <container> bash
```

### Key Learnings:

* Containers can fail silently
* Logs are the first debugging step
* Exit codes indicate system behavior

---

## 🔹 6. Common Errors & Fixes

| Problem               | Cause            | Fix                    |
| --------------------- | ---------------- | ---------------------- |
| dockerbuild not found | Typo             | `docker build`         |
| package.json missing  | File not created | `npm init -y`          |
| Port already in use   | Conflict         | Change host port       |
| Container exits       | App failure      | Check logs             |
| Encoding issue        | UTF mismatch     | Save as UTF-8          |
| Code not updating     | Static image     | Rebuild or use volumes |

---

## 🔹 7. Volumes & Live Development

```bash
docker run -v %cd%:/app myapp
```

👉 Enables real-time code updates without rebuilding images

---

## 🔹 8. Multi-Container Setup (Docker Compose)

* Python app container
* MySQL database container

```yaml
services:
  app:
  db:
```

---

## 🔹 9. Service Communication

```python
host = "db"
```

👉 Containers communicate using service names as hostnames

---

## 🔹 10. Database Integration (MySQL)

* Auto database creation using environment variables
* Connected Python app to MySQL
* Executed SQL queries inside container

---

## 🔹 11. Real-World Issue: Service Readiness

### Problem:

```text
App starts before DB → connection fails
```

### Solution:

* Retry logic
* Wait until DB is ready

```python
while True:
    try:
        connect()
        break
    except:
        sleep()
```

---

## 🔹 12. Container Lifecycle

| State      | Meaning                |
| ---------- | ---------------------- |
| Running    | Active process         |
| Exited (0) | Completed successfully |
| Exited (1) | Error occurred         |

---

## 🔹 13. Networking Concept

```text
Container → Container communication via service name
```

---

## 🔹 14. Interactive Learning Visuals

To improve understanding, I created **two interactive HTML tools**:

* 📊 Visual Docker Commands
* 📘 Structured Notes System

These help:

* Visualize Docker workflows
* Quickly revise concepts
* Connect theory with practice

---

# 🧪 Project Structure

```text
Docker/
│
├── test_docker/          # Node.js Docker app
├── docker-ai-app/        # Python + MySQL (Compose)
├── docker_commands_visual.html
├── docker_comprehensive_notes.html
├── journey.html
├── index.html
└── learning.md
```

---

# ⚙️ Commands Cheat Sheet

```bash
docker build -t app .
docker run -d -p 4000:3000 app
docker ps
docker logs <id>
docker exec -it <id> bash
docker-compose up --build
docker-compose down -v
```

---

# 🧠 Key Insights

* Docker images are static snapshots
* Containers don’t auto-update code
* Services may not be ready even if started
* Debugging starts with logs

---

# 🚀 What I Built

✅ Containerized Node.js app
✅ Multi-container system (Python + MySQL)
✅ Retry logic for service readiness
✅ Interactive documentation (HTML site)
✅ Debugged real-world Docker issues

---

# 🔥 What Makes This Different

This is not just:

```text
Following tutorials ❌
```

This is:

```text
Learning through debugging real problems ✅
```

---

# 🎯 Next Goals

* [ ] Build FastAPI backend
* [ ] Add API endpoints
* [ ] Integrate AI models
* [ ] Add persistent storage
* [ ] Deploy full system

---

# 🧠 Final Takeaway

> Docker is not just a tool — it’s a system for building, debugging, and running applications consistently across environments.

---

# 🙌 Status

```text
Beginner → Intermediate (Hands-on Docker + Backend Systems)
```

---

# 👨‍💻 Author

**Abhoy Ghosh**
Learning in public 🚀
