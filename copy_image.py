import shutil
import os

src = r"C:\Users\babus\.gemini\antigravity\brain\16be1b66-3492-420e-b028-157b99163267\shree_clean_1781591068730.png"
dst = os.path.join(os.path.dirname(__file__), "shree.png")
old_dst = os.path.join(os.path.dirname(__file__), "shree.jpg")

# Clean up old image if it exists
if os.path.exists(old_dst):
    try:
        os.remove(old_dst)
    except Exception:
        pass

try:
    shutil.copy(src, dst)
    print(f"SUCCESS: Clean watermark-free image copied to {dst}")
except Exception as e:
    print(f"FAILED: {e}")
