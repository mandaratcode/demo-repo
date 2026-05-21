# FastAPI Baseline & Git Learning Lab 🚀

Welcome! This repository is a simple playground designed to help you learn **Git, GitHub, Branches, and Pull Requests**, while running a baseline **FastAPI** web application.

---

## 🛠️ Running the FastAPI Project

To run this application locally, follow these steps:

### 1. Create a Python Virtual Environment
Keep your dependencies isolated:
```bash
python -m venv .venv
```

### 2. Activate the Virtual Environment
- **Windows (Command Prompt):**
  ```cmd
  .venv\Scripts\activate.bat
  ```
- **Windows (PowerShell):**
  ```powershell
  .venv\Scripts\Activate.ps1
  ```
- **macOS / Linux:**
  ```bash
  source .venv/bin/activate
  ```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the Uvicorn Dev Server
```bash
uvicorn main:app --reload
```
Open your browser and navigate to:
- App: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
- Auto-generated Swagger Docs: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

---

## 🎓 Git & GitHub Lab Guide

Let's use this project to practice essential Git commands.

### Phase 1: Checking Status & Initial Commit (on `main`)

#### 1. Check current status
See what Git is tracking. You'll see the files we just created listed as **untracked** (red):
```bash
git status
```

#### 2. Stage the files for a commit
Tell Git which files you want to include in your next snapshot:
```bash
git add .
```
*(If you run `git status` again, you will see the files are now **staged** and colored green)*

#### 3. Commit your changes
Save the snapshot locally with a meaningful message:
```bash
git commit -m "feat: initialize baseline FastAPI project"
```

#### 4. Check the commit history
Verify your commit was successfully created:
```bash
git log --oneline
```

---

### Phase 2: Connecting to GitHub 🌐

To push this repository to GitHub:
1. Go to [GitHub](https://github.com) and create a new repository (do **NOT** initialize it with a README, gitignore, or license).
2. Copy the URL of your new GitHub repository (looks like `https://github.com/username/demo-repo.git`).
3. Run the following commands in your terminal:
   ```bash
   # Add your GitHub repository as the remote destination named 'origin'
   git remote add origin <YOUR_GITHUB_REPO_URL>
   
   # Rename the default branch to 'main' if it isn't already
   git branch -M main
   
   # Push the main branch to GitHub and set the upstream tracking
   git push -u origin main
   ```

---

### Phase 3: Branching & Pull Requests (PRs) 🌿

Branches allow you to work on new features without breaking the working code on `main`.

#### 1. Create and switch to a new branch
Let's create a branch named `feature/about-route` to add an `/about` page:
```bash
git checkout -b feature/about-route
```
*(Verify you are on the new branch by running `git branch`)*

#### 2. Make a change in `main.py`
Add an `/about` route to `main.py`.

#### 3. Commit the change on your feature branch
```bash
git add main.py
git commit -m "feat: add /about route"
```

#### 4. Push the branch to GitHub
```bash
git push -u origin feature/about-route
```

#### 5. Open a Pull Request (PR)
- Go to your repository page on GitHub.
- You'll see a yellow banner: **"Compare & pull request"**. Click it!
- A **Pull Request** is a request to merge the code from your feature branch (`feature/about-route`) into the stable branch (`main`).
- Add a title and description, then click **"Create pull request"**.
- After reviewing or running checks, click **"Merge pull request"** and **"Confirm merge"** to integrate your code!

#### 6. Clean up locally
Switch back to `main` and pull the merged changes:
```bash
git checkout main
git pull origin main
```
