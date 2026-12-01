with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

font_faces = """<style>
/* ==================== AS-SUNNAH FOUNDATION OFFICIAL REVERSE-ENGINEERED FONTS ==================== */
@font-face {
  font-family: 'Bornomala';
  src: url('./fonts/Bornomala-Regular.woff2') format('woff2'),
       url('./fonts/Bornomala-Regular.ttf') format('truetype');
  font-weight: 400;
  font-style: normal;
  font-display: swap;
}

@font-face {
  font-family: 'Bornomala';
  src: url('./fonts/Bornomala-Bold.woff2') format('woff2'),
       url('./fonts/Bornomala-Bold.ttf') format('truetype');
  font-weight: 700;
  font-style: normal;
  font-display: swap;
}

@font-face {
  font-family: 'UbuntuSans';
  src: url('./fonts/UbuntuSans.woff2') format('woff2');
  font-weight: 500 700;
  font-style: normal;
  font-display: swap;
}

@font-face {
  font-family: 'PublicSans';
  src: url('./fonts/PublicSans-Regular.ttf') format('truetype');
  font-weight: 400;
  font-style: normal;
  font-display: swap;
}

@font-face {
  font-family: 'PublicSans';
  src: url('./fonts/PublicSans-Medium.ttf') format('truetype');
  font-weight: 500;
  font-style: normal;
  font-display: swap;
}

@font-face {
  font-family: 'PublicSans';
  src: url('./fonts/PublicSans-SemiBold.ttf') format('truetype');
  font-weight: 600;
  font-style: normal;
  font-display: swap;
}

@font-face {
  font-family: 'PublicSans';
  src: url('./fonts/PublicSans-Bold.ttf') format('truetype');
  font-weight: 700;
  font-style: normal;
  font-display: swap;
}

/* ==================== 1. DESIGN TOKENS & RESET (/unslop) ==================== */
:root {
  --forest: #103e31;
  --forest2: #155541;
  --emerald: #267d61;
  --lime: #e5f2e9;
  --cream: #faf9f5;
  --gold: #c5a267;
  --gold-light: #e9d7ac;
  --ink: #23332d;
  --muted: #697c72;
  --stroke: rgba(35, 51, 45, 0.09);
  --stroke-solid: #e5e9e2;
  --white: #ffffff;
  --shadow: 0 16px 48px rgba(23, 61, 45, 0.06);
  --shadow-sm: 0 4px 16px rgba(23, 61, 45, 0.04);
  --font: 'UbuntuSans', 'Bornomala', 'Noto Sans Bengali', system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
  --font-display: 'UbuntuSans', 'Bornomala', 'Noto Sans Bengali', system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
  --font-sans: 'PublicSans', 'UbuntuSans', 'Bornomala', 'Noto Sans Bengali', system-ui, sans-serif;
}"""

old_top_style = """<style>
/* ==================== 1. DESIGN TOKENS & RESET (/unslop) ==================== */
:root {
  --forest: #103e31;
  --forest2: #155541;
  --emerald: #267d61;
  --lime: #e5f2e9;
  --cream: #faf9f5;
  --gold: #c5a267;
  --gold-light: #e9d7ac;
  --ink: #23332d;
  --muted: #697c72;
  --stroke: rgba(35, 51, 45, 0.09);
  --stroke-solid: #e5e9e2;
  --white: #ffffff;
  --shadow: 0 16px 48px rgba(23, 61, 45, 0.06);
  --shadow-sm: 0 4px 16px rgba(23, 61, 45, 0.04);
  --font: 'Noto Sans Bengali', system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
  --font-display: 'Noto Sans Bengali', system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
  --font-sans: 'Plus Jakarta Sans', 'Noto Sans Bengali', system-ui, sans-serif;
}"""

if old_top_style in html:
    html = html.replace(old_top_style, font_faces, 1)
    print("Replaced font style successfully!")
else:
    print("Old style not found!")

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
