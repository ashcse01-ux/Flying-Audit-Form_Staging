import re

with open('style.css', 'r') as f:
    css = f.read()

# 1. Update .app-body to be centered on ultrawide screens
css = re.sub(r'(\.app-body\s*\{[^}]*)(\})', r'\1    max-width: 1400px;\n    margin: 0 auto;\n    width: 100%;\n\2', css)

# 2. Update .nav-buttons to align with form by pushing it past the sidebar
nav_buttons_pattern = r'\.nav-buttons\s*\{[^\}]*\}'
new_nav_buttons = '''.nav-buttons {
    display: flex;
    justify-content: space-between;
    align-items: center;
    width: 100%;
    max-width: 1400px;
    margin: 0 auto;
    padding-left: var(--sidebar-width);
    transition: all 0.3s;
}'''
css = re.sub(nav_buttons_pattern, new_nav_buttons, css)

# 3. Add to mobile media query to remove padding-left from nav-buttons
mobile_mq_pattern = r'(@media\s*\(\s*max-width:\s*768px\s*\)\s*\{)'
mobile_mq_replacement = r'\1\n    .nav-buttons {\n        padding-left: 0;\n    }\n'
css = re.sub(mobile_mq_pattern, mobile_mq_replacement, css)

with open('style.css', 'w') as f:
    f.write(css)

print("Layout fixed!")
