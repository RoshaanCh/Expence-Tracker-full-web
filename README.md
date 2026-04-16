# 💰 Expense Tracker - Deployment Guide

## Deploy to Vercel (2 Easy Ways)

### **Option 1: Using Vercel CLI (Fastest)**

1. **Install Vercel CLI:**
   ```bash
   npm install -g vercel
   ```

2. **Navigate to your project:**
   ```bash
   cd e:\python\practice
   ```

3. **Rename the HTML file to index.html:**
   ```bash
   ren expense_tracker.html index.html
   ```

4. **Deploy with one command:**
   ```bash
   vercel
   ```

5. **Follow the prompts:**
   - Select "Y" to deploy
   - Choose production when asked
   - Your app will be live!

---

### **Option 2: Using GitHub + Vercel (Recommended)**

1. **Install Git and initialize your repo:**
   ```bash
   cd e:\python\practice
   git init
   git add .
   git commit -m "Initial commit: Expense Tracker"
   ```

2. **Rename the HTML file:**
   ```bash
   ren expense_tracker.html index.html
   ```

3. **Create a GitHub repository:**
   - Go to https://github.com/new
   - Name it `expense-tracker`
   - Create the repo (don't initialize with README)

4. **Push your code:**
   ```bash
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/expense-tracker.git
   git push -u origin main
   ```

5. **Deploy on Vercel:**
   - Go to https://vercel.com/new
   - Click "Import Git Repository"
   - Select your `expense-tracker` repo
   - Click Deploy
   - Your app will be live!

---

## ✅ What's Included

- ✨ Beautiful UI with glassmorphism design
- 📱 Fully responsive (mobile, tablet, desktop)
- 💾 Data saved locally in browser (localStorage)
- 📊 Expense tracking & filtering
- 📥 Export data as JSON
- 🔐 Your data is 100% private

---

## 📝 Project Structure

```
expense-tracker/
├── index.html              # Main app file
├── package.json            # Project metadata
├── vercel.json            # Vercel configuration
├── .gitignore             # Git ignore file
└── README.md              # This file
```

---

## 🌐 Your Live URL

After deployment, you'll get a URL like:
```
https://expense-tracker-xxxxx.vercel.app
```

Share this link to use your app anytime, anywhere!

---

## 🚀 Next Steps (Optional Features)

- Add a backend (Python Flask/FastAPI) for cloud data storage
- Add authentication for multiple users
- Create mobile app version
- Add chart visualization

---

Enjoy your expense tracker! 🎉
