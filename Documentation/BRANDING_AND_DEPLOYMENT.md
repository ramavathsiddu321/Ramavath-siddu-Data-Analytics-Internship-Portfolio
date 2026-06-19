# 🌐 Personal Branding & GitHub Pages Deployment Guide

This guide outlines professional branding recommendations for Ramavath Siddu (LinkedIn, GitHub bio, Resume) and details the technical steps to deploy the interactive portfolio website on **GitHub Pages**.

---

## 👔 1. Personal Branding Recommendations

To stand out in competitive campus and off-campus placements, the candidate's public profiles must present a unified professional identity.

### A. LinkedIn Profile Optimization
* **Headline**:  
  `Data Analyst | B.Tech ECE (University of Delhi) | Minor in AI & Machine Learning | Python • SQL • Power BI • SciPy`
* **About Summary**:  
  > *"I am an Electronics & Communication Engineering (ECE) B.Tech student at the University of Delhi, specializing in Artificial Intelligence & Machine Learning (AIML). I bridge the gap between engineering system design, predictive modeling, and business intelligence.*
  > 
  > *During my Data Analytics internship at ApexPlanet Software, I processed transactional records representing ₹139.4 Million in gross revenue. I engineered Pandas cleaning scripts, normalized SQLite databases, designed interactive Power BI dashboards, and statistically validated demographics with SciPy (p-values > 0.05). I also designed customer churn cohort retention models and built collaborative filtering ML recommenders in Python.*
  > 
  > *I am passionate about consulting, analytics engineering, and data science. Let’s connect to discuss how data-driven architectures can optimize business CAC, logistics, and retention."*
* **Featured Projects Section**:  
  Pin the link to the GitHub repository and include the URL of the deployed interactive web portfolio, featuring the slide presentation and dashboard screenshots.

### B. GitHub Profile Setup
* **Profile Bio**:  
  `B.Tech ECE + AIML Minor @ DU. Passionate about Data Wrangling, Relational Database Modeling, and Statistical validation. Former Data Analytics Intern @ ApexPlanet.`
* **Pinned Repositories**:  
  Pin the `Ramavath-siddu-Data-Analytics-Internship-Portfolio` repository. Ensure it contains a clean, well-formatted README acting as the portal homepage.

---

## 🚀 2. GitHub Pages Deployment Guide

Follow these steps to deploy the interactive portfolio site:

### Step 1: Verify the File Paths in HTML & CSS
Ensure all relative paths in `Website/index.html` are correct:
* The stylesheet is referenced as `<link rel="stylesheet" href="style.css">`.
* The JavaScript file is referenced as `<script src="script.js"></script>`.
* Any images referenced from the `Assets` folder should use proper parent directory steps: e.g. `../Assets/Screenshots/Customer_Segmentation.png`.

### Step 2: Initialize Git & Commit Files
Open Git Bash (or PowerShell) in the root directory:
```bash
# Navigate to the workspace
cd "c:\Users\cadet\Desktop\internship\Task_5\Ramavath-siddu-Data-Analytics-Internship-Portfolio"

# Initialize git repository (if not already done)
git init

# Stage all files
git add .

# Commit changes with a professional message
git commit -m "feat: complete master portfolio audit, website rebuild, and task-5 integrations"
```

### Step 3: Publish to GitHub
Create a new repository on GitHub named `Ramavath-siddu-Data-Analytics-Internship-Portfolio` (leave it empty without checking README or gitignore options):
```bash
# Add the remote repository URL
git remote add origin https://github.com/ramavathsiddu321/Ramavath-siddu-Data-Analytics-Internship-Portfolio.git

# Rename the branch to main (if default is master)
git branch -M main

# Push code to GitHub
git push -u origin main
```

### Step 4: Configure GitHub Pages
1. Go to the repository page on GitHub.
2. Click on the **Settings** tab (the gear icon on the top menu bar).
3. Under the left-hand navigation column, scroll down to the **Code and automation** section and click on **Pages**.
4. Under the **Build and deployment** settings:
   * **Source**: Select `Deploy from a branch`.
   * **Branch**: Under the dropdown menus, select `main`.
   * **Folder**: In the next dropdown, choose `/Website` (or select `/ (root)` if you move your web files to root. For this layout, select `main` branch and the folder where `index.html` sits, which is `/Website`).
   * Click **Save**.

### Step 5: Verify Deployment
1. Wait 1 to 2 minutes for GitHub Actions to compile and deploy the site.
2. Refresh the GitHub Pages settings tab. A message will appear at the top:  
   *`"Your site is live at https://ramavathsiddu321.github.io/Ramavath-siddu-Data-Analytics-Internship-Portfolio/Website/"`*
3. Click the link to test rendering, responsiveness, filters, modals, and counter animations.
