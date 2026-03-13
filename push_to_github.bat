@echo off
REM Push ai-mini-text-summarizer to GitHub for user hwkxhh

cd /d C:\Users\bisha\.openclaw\workspace\projects\2025-03-ai-mini-1-text-summarizer

echo Initializing git repo (if not already)...
git init

echo Adding files...
git add .

echo Creating commit...
git commit -m "2025-03-13: feat: initial text summarizer mini project" || echo Commit may already exist.

echo Setting main branch...
git branch -M main

echo Setting remote origin...
git remote remove origin 2>nul
git remote add origin https://github.com/hwkxhh/ai-mini-text-summarizer.git

echo Pushing to GitHub...
git push -u origin main

pause
