@echo off
echo ====================================================
echo INITIALIZING AND PUSHING TO GITHUB
echo ====================================================
echo.

if not exist .git (
    echo [INFO] Git repository not initialized here. Initializing...
    git init
    if %ERRORLEVEL% neq 0 (
        echo [ERROR] Failed to initialize git repository.
        pause
        exit /b %ERRORLEVEL%
    )
)

echo [INFO] Configuring remote origin pointing to:
echo https://github.com/bsrikumar855-dot/Portfolio
echo.
git remote | findstr /R /C:"^origin$" >nul
if %ERRORLEVEL% equ 0 (
    git remote set-url origin https://github.com/bsrikumar855-dot/Portfolio
) else (
    git remote add origin https://github.com/bsrikumar855-dot/Portfolio
)

echo.
echo Standardizing main branch name...
git branch -M main

echo.
echo Running: git add .
git add .
if %ERRORLEVEL% neq 0 (
    echo [ERROR] Failed to stage files.
    pause
    exit /b %ERRORLEVEL%
)

echo.
echo Running: git commit
git commit -m "Update portfolio: symmetrical about layout, custom 3D gold cursor, and Resend API contact integration"

echo.
echo Pushing changes to GitHub main branch...
git push -u origin main
if %ERRORLEVEL% neq 0 (
    echo.
    echo ====================================================
    echo [ERROR] Failed to push changes to GitHub.
    echo Make sure you are authenticated with Git/GitHub on this machine.
    echo ====================================================
    pause
    exit /b %ERRORLEVEL%
)

echo.
echo ====================================================
echo SUCCESS: Changes pushed successfully to GitHub!
echo ====================================================
pause
