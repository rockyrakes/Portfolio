import re

css = """
    :root {
      --primary: #2563eb;
      --secondary: #fbbf24;
      --bg-light: #ffffff;
      --text-dark: #1f2937;
      --text-muted: #6b7280;
      --bg-alt: #f3f4f6;
      --border-color: #e5e7eb;
    }

    * { margin: 0; padding: 0; box-sizing: border-box; }

    body {
      font-family: 'Inter', 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
      background: var(--bg-light);
      color: var(--text-dark);
      overflow-x: hidden;
      position: relative;
    }

    .animated-bg {
      position: fixed; width: 100%; height: 100%; top: 0; left: 0; z-index: -1;
      background: linear-gradient(135deg, #ffffff 0%, #f9fafb 50%, #f3f4f6 100%);
    }

    .particle { display: none; }
    .cursor-glow { display: none; }

    /* Navbar */
    .navbar {
      position: fixed; width: 100%; display: flex; justify-content: space-between; align-items: center;
      padding: 25px 8%; background: rgba(255, 255, 255, 0.9); backdrop-filter: blur(10px);
      border-bottom: 1px solid var(--border-color); z-index: 1000; transition: all 0.3s ease;
    }
    .navbar.scrolled { padding: 15px 8%; box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05); }
    .logo { font-size: 1.8rem; font-weight: 700; color: var(--text-dark); letter-spacing: 1px; font-family: 'Space Grotesk', sans-serif; }
    .nav-links { display: flex; gap: 40px; }
    .nav-links a { color: var(--text-muted); text-decoration: none; font-size: 1rem; font-weight: 500; transition: color 0.3s ease; position: relative; }
    .nav-links a::after { content: ''; position: absolute; width: 0; height: 2px; bottom: -5px; left: 0; background: var(--primary); transition: width 0.3s ease; }
    .nav-links a:hover { color: var(--primary); }
    .nav-links a:hover::after { width: 100%; }

    /* Hero */
    .hero { min-height: 100vh; display: flex; align-items: center; justify-content: space-between; padding: 150px 8% 100px; position: relative; }
    .hero-content { flex: 1; max-width: 600px; z-index: 1; }
    .hero-tag { display: inline-block; padding: 8px 20px; background: #eff6ff; border: 1px solid #bfdbfe; border-radius: 50px; color: var(--primary); font-size: 0.9rem; font-weight: 600; margin-bottom: 20px; }
    .hero h1 { font-family: 'Space Grotesk', sans-serif; font-size: 4.5rem; line-height: 1.2; margin-bottom: 20px; color: var(--text-dark); }
    .hero p { font-size: 1.25rem; color: var(--text-muted); margin-bottom: 40px; line-height: 1.6; }
    
    .cta-buttons { display: flex; gap: 20px; }
    .btn-primary { padding: 15px 40px; background: var(--primary); border: none; border-radius: 8px; color: white; font-size: 1.1rem; font-weight: 600; cursor: pointer; transition: all 0.3s ease; }
    .btn-primary:hover { background: #1d4ed8; transform: translateY(-2px); }
    .btn-secondary { padding: 15px 40px; background: transparent; border: 2px solid var(--border-color); border-radius: 8px; color: var(--text-dark); font-size: 1.1rem; font-weight: 600; cursor: pointer; transition: all 0.3s ease; }
    .btn-secondary:hover { border-color: var(--primary); color: var(--primary); transform: translateY(-2px); }
    
    .hero-visual { flex: 1; display: flex; justify-content: center; align-items: center; position: relative; }
    .code-window { width: 500px; background: #1f2937; border-radius: 12px; overflow: hidden; box-shadow: 0 20px 40px rgba(0,0,0,0.1); border: 1px solid #374151; }
    .window-header { display: flex; align-items: center; padding: 15px; background: #111827; border-bottom: 1px solid #374151; }
    .window-dots { display: flex; gap: 8px; }
    .dot { width: 12px; height: 12px; border-radius: 50%; }
    .dot.red { background: #ef4444; }
    .dot.yellow { background: var(--secondary); }
    .dot.green { background: #22c55e; }
    .code-content { padding: 20px; font-family: 'Courier New', monospace; font-size: 0.9rem; line-height: 1.6; color: #e5e7eb; }
    .keyword { color: #c678dd; }
    .function { color: #61afef; }
    .string { color: #98c379; }

    /* Skills */
    .skills-section { padding: 100px 8%; position: relative; background: var(--bg-light); border-top: 1px solid var(--border-color); }
    .section-header { text-align: center; margin-bottom: 80px; }
    .section-title { font-family: 'Space Grotesk', sans-serif; font-size: 3.5rem; color: var(--text-dark); margin-bottom: 15px; }
    .section-subtitle { font-size: 1.2rem; color: var(--text-muted); }
    .skills-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 30px; }
    .skill-card { padding: 40px 30px; background: var(--bg-light); border: 1px solid var(--border-color); border-radius: 20px; transition: all 0.4s ease; cursor: pointer; box-shadow: 0 4px 6px -1px rgba(0,0,0,0.02); }
    .skill-card:hover { transform: translateY(-10px); border-color: var(--primary); box-shadow: 0 20px 25px -5px rgba(0,0,0,0.05); }
    .skill-icon { width: 60px; height: 60px; margin-bottom: 20px; }
    .skill-card h3 { font-size: 1.5rem; margin-bottom: 15px; color: var(--text-dark); }
    .skill-card p { color: var(--text-muted); line-height: 1.6; }
    .skill-bar { margin-top: 20px; height: 6px; background: var(--bg-alt); border-radius: 10px; overflow: hidden; }
    .skill-progress { height: 100%; background: var(--primary); border-radius: 10px; transition: width 1s ease; }

    /* Projects */
    .projects-section { padding: 100px 8%; background: var(--bg-alt); border-top: 1px solid var(--border-color); border-bottom: 1px solid var(--border-color); }
    .project-filters { display: flex; justify-content: center; gap: 15px; margin-bottom: 50px; flex-wrap: wrap; }
    .filter-btn { padding: 10px 25px; background: var(--bg-light); border: 1px solid var(--border-color); border-radius: 50px; color: var(--text-muted); font-size: 1rem; font-weight: 500; cursor: pointer; transition: all 0.3s ease; }
    .filter-btn:hover { color: var(--primary); border-color: var(--primary); }
    .filter-btn.active { background: var(--primary); color: white; border-color: var(--primary); }
    .projects-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(350px, 1fr)); gap: 40px; }
    .project-card { background: var(--bg-light); border: 1px solid var(--border-color); border-radius: 20px; overflow: hidden; transition: all 0.4s ease; cursor: pointer; box-shadow: 0 4px 6px -1px rgba(0,0,0,0.02); }
    .project-card:hover { transform: translateY(-10px); box-shadow: 0 20px 25px -5px rgba(0,0,0,0.08); border-color: var(--primary); }
    
    .project-image-wrapper { width: 100%; height: 220px; overflow: hidden; position: relative; }
    .project-image { width: 100%; height: 100%; background: #e5e7eb; display: flex; align-items: center; justify-content: center; font-size: 3.5rem; transition: transform 0.6s ease; }
    .project-card:hover .project-image { transform: scale(1.05); }
    
    .project-content { padding: 30px; }
    .project-tag { display: inline-block; padding: 5px 15px; background: #eff6ff; border-radius: 20px; font-size: 0.85rem; color: var(--primary); margin-bottom: 15px; font-weight: 600; text-transform: uppercase; letter-spacing: 0.5px; }
    .project-card h3 { font-size: 1.6rem; margin-bottom: 15px; color: var(--text-dark); }
    .project-card p { color: var(--text-muted); line-height: 1.6; margin-bottom: 20px; }
    .project-tech { display: flex; gap: 10px; flex-wrap: wrap; }
    .tech-badge { padding: 5px 12px; background: var(--bg-alt); border-radius: 15px; font-size: 0.8rem; color: var(--text-muted); border: 1px solid var(--border-color); }

    /* About */
    .about-section { min-height: 100vh; padding: 100px 8%; display: flex; align-items: center; justify-content: center; background: var(--bg-light); }
    .about-container { max-width: 900px; background: var(--bg-light); border: 1px solid var(--border-color); border-radius: 30px; padding: 60px; box-shadow: 0 10px 40px rgba(0,0,0,0.03); text-align: center; }
    .about-container h2 { color: var(--text-dark); font-size: 3rem; margin-bottom: 30px; font-family: 'Space Grotesk', sans-serif; }
    .about-container p { color: var(--text-muted); font-size: 1.2rem; line-height: 1.8; margin-bottom: 20px; }

    /* Contact */
    .contact-section { padding: 100px 8%; text-align: center; background: var(--bg-alt); border-top: 1px solid var(--border-color); }
    .contact-content { max-width: 600px; margin: 0 auto; }
    .contact-form { margin-top: 50px; display: flex; flex-direction: column; gap: 20px; }
    .form-input { padding: 15px 20px; background: var(--bg-light); border: 1px solid var(--border-color); border-radius: 10px; color: var(--text-dark); font-size: 1rem; transition: all 0.3s ease; font-family: 'Inter', sans-serif; }
    .form-input:focus { outline: none; border-color: var(--primary); box-shadow: 0 0 0 3px rgba(37,99,235,0.1); }
    textarea.form-input { min-height: 150px; resize: vertical; }
    .social-links { display: flex; justify-content: center; gap: 30px; margin-top: 50px; }
    .social-link { width: 52px; height: 52px; border-radius: 50%; background: var(--bg-light); border: 1px solid var(--border-color); display: flex; align-items: center; justify-content: center; transition: all 0.3s ease; }
    .social-link img { width: 22px; height: 22px; filter: grayscale(100%) opacity(0.6); transition: all 0.3s ease; }
    .social-link:hover { transform: translateY(-6px); border-color: var(--primary); background: var(--primary); box-shadow: 0 10px 15px -3px rgba(37,99,235,0.3); }
    .social-link:hover img { filter: grayscale(0%) brightness(200%); }

    /* Footer */
    footer { padding: 40px 8%; text-align: center; border-top: 1px solid var(--border-color); background: var(--bg-light); color: var(--text-muted); font-size: 0.9rem; }

    /* Responsive */
    @media (max-width: 968px) {
      .hero { flex-direction: column; text-align: center; padding-top: 120px; }
      .hero h1 { font-size: 3rem; }
      .hero-visual { margin-top: 50px; }
      .code-window { width: 100%; max-width: 500px; }
      .nav-links { display: none; }
      .cta-buttons { justify-content: center; }
    }
    @media (max-width: 600px) {
      .hero h1 { font-size: 2.5rem; }
      .cta-buttons { flex-direction: column; }
      .navbar { padding: 20px 5%; }
      .section-title { font-size: 2.5rem; }
      .social-links { gap: 20px; }
      .social-link { width: 46px; height: 46px; }
      .social-link img { width: 20px; height: 20px; }
    }
"""

with open("c:/Users/losth/OneDrive/Desktop/Portfolio/index.html", "r", encoding="utf-8") as f:
    html = f.read()

# Replace everything from <style> to </style>
html = re.sub(r"<style>.*?</style>", f"<style>\n{css}\n  </style>", html, flags=re.DOTALL)

with open("c:/Users/losth/OneDrive/Desktop/Portfolio/index.html", "w", encoding="utf-8") as f:
    f.write(html)
