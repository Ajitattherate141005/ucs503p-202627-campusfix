
# CampusFix

### Smart Campus Grievance and Complaint Management System

**UCS503 - Software Engineering**

Thapar Institute of Engineering and Technology, Patiala

---

## Project Information

| Field | Details |
|---|---|
| Student | Ajit Singh |
| Roll Number | 1024030329 |
| Programme | BE Third Year, COE |
| Faculty Advisor | Dr. Jhonsy Bansal |
| Project Type | Individual |
| Academic Session | 2026-2027 |

## Introduction

CampusFix is a web-based campus grievance and complaint
management system designed to simplify the reporting,
tracking and resolution of campus infrastructure issues.

The platform provides separate interfaces for students
and administrators, enabling structured complaint
management and transparent status tracking.

## Key Features

### Student Portal

- Student registration and authentication
- Complaint submission
- Complaint history
- Complaint status tracking
- Search and filtering

### Administrator Portal

- Administrator authentication
- Complaint management dashboard
- Complaint status modification
- Search and filtering
- Dashboard statistics

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | HTML, CSS |
| Backend | Python Flask |
| Database | SQLite |
| Template Engine | Jinja |
| Authentication | Session-based authentication |
| Documentation | LaTeX and Markdown |
| System Modelling | UML and TikZ |
| Version Control | Git and GitHub |

## System Architecture

The application follows a three-layer architecture:

1. Presentation Layer
2. Application Layer
3. Database Layer

![System Architecture](assets/07_Architecture.png)

## Software Development Life Cycle

The project uses an iterative SDLC design model.

![SDLC Diagram](assets/05_SDLC.png)

## Software Engineering Diagrams

### Use Case Diagram

![Use Case Diagram](assets/01_Use_Case.png)

### Class Diagram

![Class Diagram](assets/02_Class.png)

### Activity Diagram

![Activity Diagram](assets/03_Activity.png)

### Sequence Diagram

![Sequence Diagram](assets/04_Sequence.png)

### Entity Relationship Diagram

![ER Diagram](assets/06_ER.png)

## Installation and Execution

### Prerequisites

- Python 3
- pip
- Modern web browser

### Installation

Navigate to the application source code directory:

```bash
cd code
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Start the Flask application:

```bash
python app.py
```

Open the following address in your browser:

http://127.0.0.1:5000

Windows users can also execute START_WINDOWS.bat.

## Testing and Evaluation

| Test Scenario | Result |
|---|---|
| Application startup | Pass |
| Student login | Pass |
| Complaint submission | Pass |
| Student logout | Pass |
| Administrator login | Pass |
| Complaint status update | Pass |
| Student status verification | Pass |

All seven reported manual demonstration checks passed.

Formal performance benchmarking, automated regression
testing and independent security assessment remain pending.

## Project Deliverables

- [Application Source Code](code/)
- [Final Project Report](project-report-final/)
- [Presentation and Diagrams](assets/)
- [Technical Journal](journals/)

## Future Scope

- Institutional single sign-on
- Automated notifications
- Complaint priority classification
- Maintenance staff assignment
- Image attachments
- Advanced analytics
- Secure cloud deployment

## Conclusion

CampusFix demonstrates the practical application of
Software Engineering principles through requirement
analysis, system design, UML modelling, database
management, implementation and functional testing.

The application is intended as a local academic prototype.

---

Developed as part of the UCS503 Software Engineering
semester project at Thapar Institute of Engineering
and Technology.
