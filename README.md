
This project demonstrates the **3 ways of creating forms in Django**:

1. **Manual HTML Form** — form built directly in the template, data handled manually in the view.
2. **Django Form (`forms.Form`)** — form defined in `forms.py`, validated by Django, but not tied to a model.
3. **ModelForm (`forms.ModelForm`)** — form linked to a model, Django generates fields automatically and saving is easy.

---

### 1. Extract the Project
Unzip the file `mysite_forms_clean.zip` somewhere on your computer.

Open a terminal / command prompt inside the extracted folder.

You should see files like: `manage.py`, `mysite/`, `pages/`, `templates/`, etc.

---

### 2. Create Virtual Environment
```bash
python -m venv venv
```

Activate it:
- **Windows:**
  ```bash
  venv\Scripts\activate
  ```
- **Mac/Linux:**
  ```bash
  source venv/bin/activate
  ```

---

### 3. Install Dependencies
Install Django using pip:

```bash
pip install -r requirements.txt
```

---

### 4. Apply Migrations
Create the database and apply migrations:

```bash
python manage.py makemigrations
python manage.py migrate
```

---

### 5. Run Development Server
```bash
python manage.py runserver
```

The server will start at:
👉 http://127.0.0.1:8000/

---

## 🔗 Available Routes

- **Way 1: Manual HTML Form**  
  [http://127.0.0.1:8000/pages/contact/manual/](http://127.0.0.1:8000/pages/contact/manual/)

- **Way 2: Django Form (`forms.Form`)**  
  [http://127.0.0.1:8000/pages/contact/form/](http://127.0.0.1:8000/pages/contact/form/)

- **Way 3: ModelForm (`forms.ModelForm`)**  
  [http://127.0.0.1:8000/pages/feedback/form/](http://127.0.0.1:8000/pages/feedback/form/)

---

## 📌 Notes
- Submitted data is stored in the database (`db.sqlite3`).
- You can also access data in Django Admin by creating a superuser:

```bash
python manage.py createsuperuser
```

Then log in at: [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)

