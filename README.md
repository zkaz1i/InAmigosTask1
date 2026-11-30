# InAmigos Foundation Website

A responsive, bilingual website developed for **InAmigos Foundation** to showcase its mission, initiatives, community activities, achievements, and social impact.

## About the Project

The website provides an accessible platform for visitors to learn about InAmigos Foundation, explore its six major initiatives, and understand the organisation's work across education, environmental sustainability, animal welfare, women's empowerment, and community development.

## Features

- **Responsive Design:** Layout adapts to desktop, tablet, and mobile screens.
- **Bilingual Interface:** Supports English and Hindi.
- **Six Dedicated Project Pages:** Individual pages for each foundation initiative.
- **Project Galleries:** Photographs showcasing activities and initiatives.
- **Light and Dark Themes:** Theme switching for a comfortable browsing experience.
- **Interactive Navigation:** Navigation menu with project dropdown links.
- **Organisation Information:** Sections covering the foundation, its work, recognition, founder, and volunteers.

## Projects Featured

| Initiative | Focus Area |
|---|---|
| Bachpanshala | Children's education and development |
| Udaan | Women's empowerment |
| Prakriti | Environmental sustainability |
| Seva | Community welfare and support |
| Jeev | Animal welfare |
| Vikas | Skill development and youth empowerment |

## Technologies Used

- **Backend:** Python, Flask
- **Frontend:** HTML5, CSS3, JavaScript
- **Templating:** Jinja2
- **Deployment:** Render
- **Version Control:** Git and GitHub

## Project Structure

```text
InAmigosTask1/
│
├── app.py
├── requirements.txt
├── CONTENT_SOURCES.md
├── README.md
│
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── project_detail.html
│   └── 404.html
│
└── static/
    ├── css/
    │   ├── style.css
    │   ├── home.css
    │   └── project.css
    │
    ├── js/
    │   └── main.js
    │
    └── images/
        ├── logo.png
        ├── founder/
        ├── volunteers/
        ├── recognition/
        └── projects/
```

## Running the Project Locally

### 1. Clone the repository

```bash
git clone https://github.com/zkaz1i/InAmigosTask1.git
```

### 2. Navigate to the project directory

```bash
cd InAmigosTask1
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python app.py
```

Open the following address in your browser:

```text
http://127.0.0.1:5000/
```

## Deployment

The application is deployed using Render.

**Live Website:** amigostask1.onrender.com

## Credits and Sources

Website content and organisational information are based on information published by InAmigos Foundation.

For further details, refer to [CONTENT_SOURCES.md](CONTENT_SOURCES.md).

**Official Website:** https://inamigosfoundation.org.in/

---

Developed as part of an internship task for **InAmigos Foundation**.
