import re

file_path = r"c:\Users\0-0\Documents\api 3\project-api--rest\frontend\style.css"

with open(file_path, 'r', encoding='utf-8') as f:
    css = f.read()

# Replace :root variables
css = css.replace("--bg-primary: #09090f;", "--bg-primary: #fff0f5;")
css = css.replace("--bg-secondary: #0f0f18;", "--bg-secondary: #ffe4e1;")
css = css.replace("--bg-card: rgba(15, 15, 24, 0.75);", "--bg-card: rgba(255, 255, 255, 0.65);")
css = css.replace("--bg-glass: rgba(255, 255, 255, 0.02);", "--bg-glass: rgba(255, 255, 255, 0.6);")
css = css.replace("--bg-hover: rgba(255, 255, 255, 0.05);", "--bg-hover: rgba(255, 255, 255, 0.4);")
css = css.replace("--bg-input: rgba(255, 255, 255, 0.04);", "--bg-input: rgba(255, 255, 255, 0.8);")

css = css.replace("--border: rgba(255, 255, 255, 0.07);", "--border: rgba(219, 112, 147, 0.25);")
css = css.replace("--border-focus: rgba(167, 139, 250, 0.5);", "--border-focus: rgba(219, 112, 147, 0.6);")

css = css.replace("--text-primary: #f5f3ff;", "--text-primary: #4a2333;")
css = css.replace("--text-secondary: #a8a3c7;", "--text-secondary: #7a4b5d;")
css = css.replace("--text-muted: #6b6494;", "--text-muted: #a37a8b;")

css = css.replace("--violet-50: #f5f3ff;", "--violet-50: #fff5f7;")
css = css.replace("--violet-300: #c4b5fd;", "--violet-300: #fca5a5;")
css = css.replace("--violet-400: #a78bfa;", "--violet-400: #fb7185;")
css = css.replace("--violet-500: #8b5cf6;", "--violet-500: #f43f5e;")
css = css.replace("--violet-600: #7c3aed;", "--violet-600: #e11d48;")
css = css.replace("--violet-700: #6d28d9;", "--violet-700: #be123c;")
css = css.replace("--violet-900: #2e1065;", "--violet-900: #881337;")

css = css.replace("--gold-300: #fcd34d;", "--gold-300: #fde047;")
css = css.replace("--gold-400: #fbbf24;", "--gold-400: #f59e0b;")
css = css.replace("--gold-500: #f59e0b;", "--gold-500: #d97706;")
css = css.replace("--gold-600: #d97706;", "--gold-600: #b45309;")

# Colors rgba replacements for Light Mode
css = css.replace("rgba(255, 255, 255, 0.08)", "rgba(219, 112, 147, 0.15)")
css = css.replace("rgba(255,255,255,0.08)", "rgba(219, 112, 147, 0.15)")
css = css.replace("rgba(255,255,255,0.03)", "rgba(219, 112, 147, 0.1)")
css = css.replace("rgba(0,0,0,0.3)", "rgba(219, 112, 147, 0.15)")
css = css.replace("rgba(0, 0, 0, 0.3)", "rgba(219, 112, 147, 0.15)")
css = css.replace("rgba(0,0,0,0.5)", "rgba(219, 112, 147, 0.2)")
css = css.replace("rgba(0, 0, 0, 0.5)", "rgba(219, 112, 147, 0.2)")
css = css.replace("rgba(0, 0, 0, 0.65)", "rgba(255, 240, 245, 0.8)") # modal overlay
css = css.replace("rgba(9, 9, 15, 0.8)", "rgba(255, 240, 245, 0.8)") # topbar blur

# Body background text
css = css.replace("Palette : Noir, Violet & Or", "Palette : Rose Clair & Or")

# Replace explicit violet RGB to rose RGB (139, 92, 246) -> (244, 63, 94)
css = css.replace("139, 92, 246", "244, 63, 94")
css = css.replace("139,92,246", "244,63,94")
# Replace secondary violet (109, 40, 217) -> (225, 29, 72)
css = css.replace("109, 40, 217", "225, 29, 72")

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(css)

print("CSS variables and hardcoded rgbas updated successfully.")
