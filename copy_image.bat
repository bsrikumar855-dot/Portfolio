@echo off
del "%~dp0shree.jpg" >nul 2>&1
copy "C:\Users\babus\.gemini\antigravity\brain\16be1b66-3492-420e-b028-157b99163267\shree_clean_1781591068730.png" "%~dp0shree.png"
if %errorlevel% equ 0 (
    echo SUCCESS: Clean watermark-free image copied to %~dp0shree.png!
) else (
    echo FAILED: Could not copy clean image. Please make sure the path is correct.
)
pause
