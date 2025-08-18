# TeraArc

TeraArc is a modern Django-based web application featuring a green, black, and white color scheme, glassmorphism UI, and responsive design. This project includes a training management system, static and media file handling, and a customizable navigation bar with logo support.

## Features
- Modern UI with glassmorphism effects
- Customizable color palette (green, black, white)
- Responsive navigation bar with logo
- Training management system
- Static and media file support
- Django admin panel

## Setup Instructions

1. **Clone the repository**
   ```powershell
   git clone <your-repo-url>
   cd "Tera Arc 2"
   ```

2. **Install dependencies**
   ```powershell
   pip install -r requirements.txt
   ```

3. **Apply migrations**
   ```powershell
   python manage.py migrate
   ```

4. **Create a superuser**
   ```powershell
   python manage.py createsuperuser
   ```

5. **Run the development server**
   ```powershell
   python manage.py runserver
   ```

6. **Access the site**
   - Main site: http://127.0.0.1:8000/
   - Admin panel: http://127.0.0.1:8000/admin/

## Project Structure
```
db.sqlite3
manage.py
main/
    static/
    templates/
    migrations/
    ...
media/
TeraArc/
website/
```

## Customization
- Update colors and UI in `main/static/main/style.css`
- Change logo in `main/static/main/logo/`
- Edit navigation in `main/templates/main/base.html`

## License
This project is for educational and demonstration purposes.
