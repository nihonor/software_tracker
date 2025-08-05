# Software Tracker

A Django-based web application for tracking and analyzing software installations, versions, and update status across systems.

## 🚀 Features

- **File Upload**: Upload Excel files containing software inventory data
- **Data Analysis**: Analyze software versions, update status, and publisher information
- **RESTful API**: Built with Django REST Framework for easy integration
- **CORS Support**: Configured for cross-origin requests from frontend applications
- **Real-time Processing**: Process Excel files and return analyzed data immediately

## 📋 Prerequisites

- Python 3.8 or higher
- pip (Python package installer)
- Git

## 🛠️ Installation

### 1. Clone the Repository

```bash
git clone <your-repository-url>
cd software_tracker
```

### 2. Create Virtual Environment

```bash
# Windows
python -m venv venv
.\venv\Scripts\Activate.ps1

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Start the Development Server

```bash
python manage.py runserver
```

The application will be available at `http://localhost:8000`

## 📁 Project Structure

```
software_tracker/
├── analysis/                 # Main Django app
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── migrations/
├── software_tracker/         # Django project settings
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── manage.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 🔧 Configuration

### CORS Settings

The application is configured to allow cross-origin requests from:

- `http://localhost:5000`
- `http://127.0.0.1:5000`

To modify CORS settings, edit `software_tracker/settings.py`:

```python
CORS_ALLOWED_ORIGINS = [
    "http://localhost:5000",
    "http://127.0.0.1:5000",
    # Add your frontend URLs here
]
```

## 📡 API Endpoints

### Upload Excel File

**Endpoint:** `POST /api/upload/`

**Description:** Upload an Excel file containing software inventory data for analysis.

**Request:**

- Method: `POST`
- Content-Type: `multipart/form-data`
- Body: Form data with `file` field containing Excel file

**Expected Excel Format:**
| Column | Description |
|--------|-------------|
| Software Name | Name of the software |
| Installed Version | Currently installed version |
| Latest Version | Latest available version |
| Status | Update status (Updated/Outdated) |

**Response:**

```json
{
  "status_counts": {
    "Updated": 15,
    "Outdated": 5
  },
  "publisher_data": {
    "Microsoft": 8,
    "Adobe": 4,
    "Google": 3
  },
  "raw_data": [
    {
      "Software Name": "Microsoft Office",
      "Installed Version": "16.0.1234.5678",
      "Latest Version": "16.0.1234.5678",
      "Status": "Updated"
    }
  ]
}
```

## 🧪 Testing the API

### Using curl

```bash
curl -X POST \
  http://localhost:8000/api/upload/ \
  -H 'Content-Type: multipart/form-data' \
  -F 'file=@/path/to/your/software_inventory.xlsx'
```

### Using Python requests

```python
import requests

url = 'http://localhost:8000/api/upload/'
files = {'file': open('software_inventory.xlsx', 'rb')}

response = requests.post(url, files=files)
print(response.json())
```

## 🔒 Security Considerations

- The application includes CORS configuration for development
- Database files (`db.sqlite3`) are excluded from version control
- Environment variables and sensitive files are ignored via `.gitignore`
- CSRF protection is enabled by default

## 🚀 Deployment

### Production Settings

Before deploying to production:

1. Set `DEBUG = False` in `settings.py`
2. Configure a production database (PostgreSQL recommended)
3. Set up proper CORS origins for your domain
4. Configure static file serving
5. Set up environment variables for sensitive data

### Environment Variables

Create a `.env` file for production settings:

```env
SECRET_KEY=your-secret-key-here
DEBUG=False
ALLOWED_HOSTS=your-domain.com
DATABASE_URL=postgresql://user:password@localhost/dbname
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

If you encounter any issues or have questions:

1. Check the [Issues](https://github.com/your-username/software_tracker/issues) page
2. Create a new issue with detailed information
3. Include error messages and steps to reproduce

## 🔄 Version History

- **v1.0.0** - Initial release with file upload and analysis functionality
- Basic Excel file processing
- RESTful API endpoints
- CORS configuration

---

**Note:** This is a development version. For production use, ensure proper security measures and testing are implemented.
