# ART BIZ

Art Biz is a fictitious B2B art consulting and event booking platform, created as part of the Full Stack Software Development program at Code Institute.

[View the live project on Render](https://artbiz-er1y.onrender.com/)

![ArtBiz Responsive Screens](https://res.cloudinary.com/dj9sie6nl/image/upload/v1796547390/artbiz_responsive_h4xjpk.jpg)

<img src="/static/images/ArtBizLogo.png" alt="Art Biz Logotype" width="200">


## Table of Contents
+ [UX](#ux)
  + [Background & Inspiration](#background--inspiration)
  + [Site Purpose](#site-purpose)
  + [Site Goal](#site-goal)
  + [Business Strategy](#business-strategy)
  + [Target Market](#target-market)
  + [Agile Methodology & User Stories](#agile-methodology--user-stories)
+ [Data Models & Database Architecture](#data-models--database-architecture)
+ [Design](#design)
  + [Wireframes](#wireframes)
  + [Colour Scheme](#colour-scheme)
  + [Typography](#typography)
  + [Imagery](#imagery)
+ [Features](#features)
  + [Existing Features](#existing-features)
  + [Future Features](#future-features)
+ [Testing](#testing)
  + [Manual & CRUD Testing](#manual--crud-testing)
  + [Validator Testing](#validator-testing)
  + [JavaScript Testing](#javascript-testing)
  + [Unfixed Bugs & Known Limitations](#unfixed-bugs--known-limitations)
+ [Technologies Used](#technologies-used)
  + [Main Languages Used](#main-languages-used)
  + [Frameworks, Libraries & Programs Used](#frameworks-libraries-programs-used)
+ [Deployment](#deployment)
  + [Version Control & Repository](#version-control--repository)
  + [Preparing the Application for Production](#preparing-the-application-for-production)
  + [Deploying to Render](#deploying-to-render)
+ [Credits](#credits)
  

## UX

### Background & Inspiration
For several years, I worked as a practicing artist and ran my own art gallery in one of Stockholm's largest shopping malls, selling both my own work and pieces by fellow artists. Through my experience in the industry, I know firsthand how difficult it is for artists to break through commercially without a traditional five-year fine arts degree or an exhaustive focus on personal branding on social media.

While unforeseen health challenges eventually forced me to step back from running the physical gallery, the next natural evolution of my business concept was always to bridge the B2B market—giving artists a fair platform to showcase and sell their work, while helping companies create vibrant, inspiring workspaces. 

In this project, fictional artists and events are used to demonstrate the platform's core Minimum Viable Product (MVP). However, the system architecture is specifically designed to scale seamlessly with future add-on features for both artists and corporate clients.

### Site Purpose
Art Biz is a full-stack web application designed to bridge the gap between contemporary artists and corporate clients. The platform allows businesses to browse curated art services, explore featured artists, and book creative workshops, art rentals, or consulting sessions online.

### Site Goal
* Provide a seamless and intuitive booking experience for corporate clients.
* Offer full **CRUD (Create, Read, Update, Delete)** functionality so users can manage their bookings and company profiles independently.
* Ensure responsive design and accessibility across desktop, tablet, and mobile devices.

### Business Strategy
Art Biz operates on a **B2B (Business-to-Business)** model, offering corporate art subscriptions, office installations, and creative team-building events. By centralizing artist portfolios and service bookings in one digital platform, Art Biz streamlines client onboarding and reduces administrative overhead.

### Target Market
* **Primary Audience:** Corporate decision-makers, office managers, and HR teams looking to enhance their workplace environment or host creative corporate events.
* **Secondary Audience:** Contemporary artists seeking corporate exposure and structured commercial collaborations.

### Agile Methodology & User Stories
This project was developed using **Agile principles** via GitHub Projects (Kanban board) to plan, prioritize, and track user stories across sprints.
* **MoSCoW Prioritization** was applied to categorize features into *Must Have*, *Should Have*, *Could Have*, and *Won't Have* to ensure a functional Minimum Viable Product (MVP) before adding enhancements.
|	Planning	|	visualization |
| :--- | :--- |
|	Agile	|	![Agile MoSCoW Prioritization  ](https://res.cloudinary.com/dj9sie6nl/image/upload/agile_project_github_tzs22w.jpg) |

## Data Models & Database Architecture

The application is built on a relational database architecture (**PostgreSQL** in production, **SQLite** during local development) structured into three modular Django apps (`booking`, `artists`, and `subscriptions`). This separation of concerns ensures scalability and prevents namespace collisions as the platform grows with more artists and corporate contracts. 
|	Planning	|	visualization |
| :--- | :--- |
|	MVC Framework	|	![MVC Framework  ](https://res.cloudinary.com/dj9sie6nl/image/upload/v1794488250/MVC_rjlqsc.jpg) |

### Key Models & Relationships

|	Planning	|	visualization |
| :--- | :--- |
|	Models	|	![ Planning moldels  ](https://res.cloudinary.com/dj9sie6nl/image/upload/models_planning_ed5dm4.jpg) |
|	Django Adminpanel	|	![Django adminpanel ](https://res.cloudinary.com/dj9sie6nl/image/upload/django_admin_cubsr1.jpg) |
|	Relations	|	![ Relations between models made in PostgreSQL ](https://res.cloudinary.com/dj9sie6nl/image/upload/sql_rqassl.jpg) |

|	App |	Function |	Models |
| :--- | :--- |
|	`subscriptions`	|	Extends Django's built-in `User` model (`first_name`, `last_name`, `email`) via a **One-to-One relationship (`OneToOneField`)** to store B2B-specific data such as `company_name`. |
|	`booking`	|	Stores the different corporate art services and events available for booking (title, description, service type, capacity/pricing). Connects a `User` and a `Service` via **Foreign Keys (`ForeignKey`)**, recording `booking_date`, `number_of_participants`, `notes`, and `status` (*Pending*, *Confirmed*, *Cancelled*). |
|	`artists`	|	Manages the portfolio and biographical details of represented artists. |


## Design 
Wireframes were created during the planning phase to establish layout hierarchy and responsive behavior across viewports.

# Wireframes
|	Planning	|	visualization |
| :--- | :--- |
|	Landingpage	|	![Landingpage](https://res.cloudinary.com/dj9sie6nl/image/upload/WF_LANDING_rjnj49.jpg) |
|	Our Service	|	![Our Service](https://res.cloudinary.com/dj9sie6nl/image/upload/WF_Service_z0zzbj.jpg) |
|	Events!	|	![Events](https://res.cloudinary.com/dj9sie6nl/image/upload/WF_events_gjrofn.jpg) |
|	Artists	|	![Artists](https://res.cloudinary.com/dj9sie6nl/image/upload/WF_ARTISTS_lieecv.jpg) |
|	Login	|	![Login](https://res.cloudinary.com/dj9sie6nl/image/upload/WF_LOGIN_f4lenf.jpg) |
|	Signup	|	![SignUp](https://res.cloudinary.com/dj9sie6nl/image/upload/WF_SIGNUP_utoaqj.jpg) |
|	404	|	![404](https://res.cloudinary.com/dj9sie6nl/image/upload/404_pn1w9q.jpg) |
|	Dashboard	|	![Dashboard](https://res.cloudinary.com/dj9sie6nl/image/upload/WF_DASHBOARD_tlexl1.jpg) |
|	Content |	![Content](https://res.cloudinary.com/dj9sie6nl/image/upload/planning_text_q9xkot.png) |

### Colour Scheme:
![Color Scheme](https://res.cloudinary.com/dj9sie6nl/image/upload/ArtBiz_design_e65u8r.jpg)<br>
A minimalist, gallery-inspired palette was chosen to let the artwork stand out:
* **`#212529` (Dark Charcoal):** Used for the navigation bar, footer, and primary text to ensure high contrast and readability.
* **`#b59780` (Warm Taupe / Sand):** Used for primary headings (`H1`), accent borders, and call-to-action buttons (`btn-artbiz`).
* **`#4a4a4a` (Slate Grey):** Used for secondary headings, subtexts, and subtle UI elements.
* **`#ffffff` (Crisp White):** Used as the main background and card surface to create clean negative space.

### Typography
*Montserrat** was selected as the primary typeface for headings, navigation, buttons, and body text to give the platform a clean, modern, and editorial feel. Imported via **Google Fonts** with `sans-serif` as the fallback font.

### Imagery
Stock photography was sourced from **Canva's** free media library. All original artworks featured on the landing page and the *Art to Office* event page were created by and belong to myself , **Camilla Dahlström**. All visual assets are hosted and delivered via **Cloudinary** for optimized loading performance.

## Features

### Existing Features

#### Navigation Bar 
Dynamically adapts based on authentication state—displaying *Sign Up* and *Sign In* for visitors, and *Dashboard* and *Log Out* for authenticated users. Collapses into a hamburger menu on mobile devices.

|	Existing Features	|	visualization |
| :--- | :--- |
|	Navigation Bar	|	![Overview of Navbar and navlinks](https://res.cloudinary.com/dj9sie6nl/image/upload/navlinks_whe2qm.jpg) |

#### Landing Page 
Features a full-width hero section introducing Art Biz's corporate value proposition, curated artwork previews, and clear call-to-action buttons.

|	Page	|	visualization |
| :--- | :--- |
|	Landing Page |	![Landingpage](https://res.cloudinary.com/dj9sie6nl/image/upload/v1794666847/Landing_site_saadcp.jpg) |

#### Artists & Services Pages
Allows potential clients to browse available artist and atworks.

|	Page	|	visualization |
| :--- | :--- |
|	Service |	![Service provided by Artbiz](https://res.cloudinary.com/dj9sie6nl/image/upload/v1794899585/service_site_fiepw5.jpg) |
|	Events |	![Events availible for bookigs](https://res.cloudinary.com/dj9sie6nl/image/upload/v1794666845/event_site_rojigw.jpg) |
|	Artist |	![Artist presentation](https://res.cloudinary.com/dj9sie6nl/image/upload/v1794666866/artists_site_biexvm.jpg) |


#### Authentication (`django-allauth`)
Custom registration flow capturing `first_name`, `last_name`, and `company_name`, alongside secure login, logout, and email verification support.

|	Page	|	visualization |
| :--- | :--- |
|	Registration |	![Custom registration](https://res.cloudinary.com/dj9sie6nl/image/upload/v1794666854/signin_signup_vio7tr.jpg) |


#### User Dashboard (Full CRUD)

|	Function	|	Specific |
| :--- | :--- |
|	Create |	Authenticated users can book new events or consulting sessions. |
|	Read |	View active and past bookings with real-time status badges (*Pending Approval*, *Confirmed*, *Cancelled*) alongside account details. |
|	Update |	Cancel bookings via a confirmation modal displaying the cancellation policy, or permanently delete the user account (`Delete Account`) with defensive confirmation prompts. |
|	Delete |	Authenticated users can book new events or consulting sessions. |
|	Admin panel |	Customized Django Admin interface displaying company names inline and in the user list overview for streamlined management. |
|	Dashboard |	 ![Dashbord](https://res.cloudinary.com/dj9sie6nl/image/upload/dashboard_kvwsla.jpg)  |
|	Cancelation |	![Modal cancelation policy](https://res.cloudinary.com/dj9sie6nl/image/upload/booking_changes_f0l16e.jpg) |

 

### Future Features
  - Artist Portal: Allow verified artists to create their own accounts, upload new artworks directly to the gallery, and track exhibition requests.
  - Art Leasing & Subscription Management: Automated recurring billing (via Stripe) for companies subscribing to rotating office art collections.
  - Interactive Virtual Gallery: An augmented reality (AR) or room-visualizer tool enabling corporate clients to preview artworks on their own office walls before booking.
  - Automated Email Notifications: Instant booking confirmations and calendar invites sent automatically to both the client and the Art Biz team.

## Testing

### Manual & CRUD Testing
All features, forms, and user permissions were manually tested across desktop and mobile viewports:

| Feature | Action | Expected Result | Pass/Fail |
| :--- | :--- | :--- | :--- |
| **User Registration** | Sign up with First Name, Last Name, Email & Company Name | User and linked `UserProfile` created in database | Pass |
| **Create Booking** | Submit booking form while logged in | Booking saved and displayed on Dashboard as *Pending* | Pass |
| **Update Booking** | Edit date/participants on an existing booking | Updated details reflected immediately on Dashboard | Pass |
| **Cancel Booking** | Confirm cancellation in modal | Booking status updated / removed | Pass |
| **Edit Profile** | Update First Name, Last Name, or Company Name | Changes saved and displayed on Dashboard & Admin | Pass |
| **Delete Account** | Confirm permanent account deletion | User logged out and `User` + `UserProfile` deleted | Pass |
| **Defensive Security** | Access `/accounts/dashboard/` or `/profile/edit/` while logged out | Redirected to Login page | Pass |
| **Form Validation (Booking)** | Submit booking form with a past date or 0 participants | Expected: Form rejected with clear validation error message | Pass |
| **Cross-User Security (IDOR)** | Logged in as User A, attempt to access /bookings/edit/<id>/ or /bookings/delete/<id>/ belonging to User B | Expected: Access denied / redirected with error message | Pass |
| **404 Error Handling** | Navigate to a non-existent URL (templates/404.html/) | Expected: Custom 404 page rendered with working navigation back to Home | Pass |
| **Responsive Design** | Test layout on mobile (375px), tablet (768px), and desktop (1440px) via Chrome DevTools | Expected: No horizontal overflow, readable text, functional navbar | Pass |

### Validator Testing

#### HTML (Validated via W3C Markup Validator)

| Page | Validation Result |
| :--- | :--- |
| Landing Page | ![Landing Page W3C validation](https://res.cloudinary.com/dj9sie6nl/image/upload/v1796473910/W3_1_y1rmps.jpg) |
| Our Service | ![Our Service W3C validation](https://res.cloudinary.com/dj9sie6nl/image/upload/v1796473912/w3_2_mzr9bg.jpg) |
| Events | ![Events W3C validation](https://res.cloudinary.com/dj9sie6nl/image/upload/v1796473907/w3_4_ccva8q.jpg) |
| Artists | ![Artists W3C validation](https://res.cloudinary.com/dj9sie6nl/image/upload/v1796473906/W3_3_xzvqsz.jpg) |

#### CSS  (Validated via W3C Jigsaw CSS Validator)

| Page | Validation Result |
| :--- | :--- |
| Landing Page | ![Landing W3C Jigsaw CSS Validator](https://res.cloudinary.com/dj9sie6nl/image/upload/v1796474986/W3CSS_ifi4wz.jpg) |

#### Python (Validated via CI Python Linter)

| App | File | Result |
| :--- | :--- | :---|
| Artists | admin | ![CI Python Linter validation- app:Artists; file:admin](https://res.cloudinary.com/dj9sie6nl/image/upload/v1796541915/Artists___admin_llbqrr.jpg) |
| Artists | forms | ![CI Python Linter validation-app:Artists; file:forms](https://res.cloudinary.com/dj9sie6nl/image/upload/v1796541915/Artists___forms_b4lf25.jpg) |
| Artists | models |![CI Python Linter validation-app:Artists; file:models](https://res.cloudinary.com/dj9sie6nl/image/upload/v1796541915/Artists___models_vvyzhz.jpg) |
| Artists | views | ![CI Python Linter validation-app:Artists; file:views](https://res.cloudinary.com/dj9sie6nl/image/upload/v1796541915/Artists___views_fmxa6j.jpg) |
| Bookings | forms | ![CI Python Linter validation-app:Bookings; file:forms](https://res.cloudinary.com/dj9sie6nl/image/upload/v1796541915/bookings___forms_nynqlu.jpg) |
| Bookings | models | ![CI Python Linter validation-app:Bookings; file:models](https://res.cloudinary.com/dj9sie6nl/image/upload/v1796541915/sub__models_urknbe.jpg) |
| Bookings | tests |![CI Python Linter validation-app:Bookings; file:tests](https://res.cloudinary.com/dj9sie6nl/image/upload/v1796541916/bookings___tests_x8is8g.jpg) |
| Bookings | views |![CI Python Linter validation-app:Bookings; file:views](https://res.cloudinary.com/dj9sie6nl/image/upload/v1796541915/bookings___view_vuxf6m.jpg) |
| Subscriptions | admin | ![CI Python Linter validation-app:Subscription; file:admin](https://res.cloudinary.com/dj9sie6nl/image/upload/v1796541915/sub___admin_uk7zay.jpg) |
| Subscriptions | forms |![CI Python Linter validation-app:Subscription; file:forms](https://res.cloudinary.com/dj9sie6nl/image/upload/v1796541915/sub___forms_ovq9bq.jpg) |
| Subscriptions | models | ![CI Python Linter validation-app:Subscription; file:models](https://res.cloudinary.com/dj9sie6nl/image/upload/v1796541915/sub__models_urknbe.jpg) |
| Subscriptions | views | ![CI Python Linter validation-app:Subscription; file:views](https://res.cloudinary.com/dj9sie6nl/image/upload/v1796541915/sub___views_a7le1y.jpg) |


* **Google PageSpeed Insights (powered by Lighthouse):** was used to evaluate performance, accessibility, best practices, and SEO on the live Render deployment, ensuring accurate, consistent results unaffected by local | Page | Screen | Result |
| :--- | :--- | :---|
| Landing | Desktop | ![PageSpeed Insights Validation, Landing page, Desktop](https://res.cloudinary.com/dj9sie6nl/image/upload/v1796552279/pagespeed1_x1kxea.jpg) |
| Landing | Mobile | ![PageSpeed Insight Validation, Landing page, Mobile](https://res.cloudinary.com/dj9sie6nl/image/upload/v1796552281/pagespeed1B_yatrwv.jpg) |
| Service | Desktop | ![PageSpeed Insight Validation, Service page, Desktop](https://res.cloudinary.com/dj9sie6nl/image/upload/v1796552282/pagespeed2_znykcx.jpg) |
| Service | Mobile | ![PageSpeed Insight Validation, Service page, Mobile](https://res.cloudinary.com/dj9sie6nl/image/upload/v1796552272/pagespeed2B_zozxch.jpg) |
| Events | Desktop | ![PageSpeed Insight Validation, Event page, Desktop](https://res.cloudinary.com/dj9sie6nl/image/upload/v1796552272/pagespeed3_zznn1e.jpg) |
| Events | Mobile | ![PageSpeed Insight Validation, Event page, Mobile](https://res.cloudinary.com/dj9sie6nl/image/upload/v1796552275/pagespeed3B_as1g8v.jpg) |
| Artists | Desktop | ![PageSpeed Insight Validation, Service page, Desktop](https://res.cloudinary.com/dj9sie6nl/image/upload/v1796552276/pagespeed4_ybzbp6.jpg) |
| Artists | Mobile | ![PageSpeed Insight Validation, Service page, Mobile](https://res.cloudinary.com/dj9sie6nl/image/upload/v1796552277/pagespeed4B_somtpw.jpg) |

"Note: Mobile performance scores on dynamic pages (such as Artists and Events) reflect high-resolution artwork uploaded via the database. All pages achieve 95–100 across Accessibility, Best Practices, and SEO."

#### JSHint / ESLint  (Validated via JSHint)

| File | Validation Result |
| :--- | :--- |
| Script.js | ![Javascript validation via JsHint](https://res.cloudinary.com/dj9sie6nl/image/upload/v1796548381/jshint_xukhab.jpg) |


* **Interactive Components:** Verified that the responsive mobile navigation toggle (hamburger menu), confirmation modals (for deleting bookings and accounts), and dismissible Django alert messages trigger and close smoothly without layout shifts.
* **Console Verification:** Inspected Chrome DevTools Console across all views and user actions to confirm zero JavaScript errors or failed resource loads.

### JavaScript Testing
As the project relies on Bootstrap 5's built-in JavaScript bundle rather than extensive custom scripts, JavaScript functionality was manually tested across Chrome, Firefox, and Safari:


### Unfixed Bugs & Known Limitations

* **Email Verification on Render:** 
Because Render’s free web services block outbound SMTP ports (ports 25, 465, and 587) to prevent spam, automated verification emails cannot be sent to new users in the deployed environment. To ensure a smooth registration flow without server timeouts, email verification is set to optional and emails are routed to Django's console backend (`console.EmailBackend`).

| Test | Solution |
| :--- | :--- |
| Test |  ![Test & solutions](https://res.cloudinary.com/dj9sie6nl/image/upload/test2_xnq866.jpg) |
| Test |  ![Test & solutions](https://res.cloudinary.com/dj9sie6nl/image/upload/test3_ukrnxi.jpg) |
  
## Technologies Used

### Main Languages Used
- HTML5
- CSS3
- JavaScript
- Python 3

### Frameworks, Libraries & Programs Used
- Django (v6.1.3)– High-level Python web framework used for MVT architecture, routing, and ORM.
- Django Allauth (v65.21.1) – Integrated user authentication, registration, and account management.
- Bootstrap 5 & Django-Bootstrap5 / Crispy Forms – Responsive grid system, cards, modals, and clean form styling.
- PostgreSQL (`psycopg2-binary` & `dj-database-url`)** – Relational database management in production.
- Cloudinary – Cloud-based image hosting and optimization.
- Gunicorn– Python WSGI HTTP server used to run the application in production.
- WhiteNoise– Static file serving directly from Django in production.
- Google Fonts– Typography, Font families:  Montserrat. San-serif was used as a default font.
- Font Awesome – Scalable vector icons for navigation, dashboard cards, and social links.
- Git & GitHub – Version control and Agile project tracking.
- Canva – Logo creation, colour palette design, and visual assets.
- Am I Responsive? – Multi-device responsiveness verification.
- Render  - Deployment
 
## Deployment

### Version Control & Repository
The site was developed using Git for version control and hosted on GitHub. Changes were committed regularly with descriptive messages and pushed to the `main` branch.

### Preparing the Application for Production
1. **Dependencies:** Installed production packages (`gunicorn`, `whitenoise`, `psycopg2-binary`, `dj-database-url`) and froze them into `requirements.txt` via `pip freeze > requirements.txt`.
2. **Procfile:** Created a `Procfile` in the root directory containing `web: gunicorn PP4.wsgi`.
3. **Settings (`settings.py`):**
   * Configured `SECRET_KEY`, `DATABASE_URL`, and `CLOUDINARY_URL` to load from environment variables.
   * Set `DEBUG = False` for production and added `.onrender.com` to `ALLOWED_HOSTS`.
   * Configured `WhiteNoise` middleware to serve static files efficiently.

### Deploying to Render
1. Created a PostgreSQL database instance on **Render** (or Supabase/Neon) and copied the external database URL.
2. Logged in to [Render](https://render.com) and clicked **New +** -> **Web Service**.
3. Connected the GitHub repository for **ArtBiz**.
4. Configured the service settings:
   * **Runtime:** Python 3
   * **Build Command:** `pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate`
   * **Start Command:** `gunicorn PP4.wsgi`
5. Added all required **Environment Variables** (`SECRET_KEY`, `DATABASE_URL`, `CLOUDINARY_URL`, `DISABLE_COLLECTSTATIC=0`).
6. Clicked **Create Web Service** and verified that the live deployed site matched the local development version.

## Credits

### Content

- W3School Online Web Tutorials 
  https://www.w3schools.com/
  Useful tutorials with flexbox, css and styling of ste site.

- Code Institute LMS
  https://codeinstitute.net/
  Learning material, Inspiration and useful tutorials

- Codepen
  https://codepen.io/
  Useful inspiration and tutorials from user. 

- Canva
  https://www.canva.com/ 
  Images, presentations are made in canva.com
  Hero image and image at the welcomepage is taken from canva´s image library.

- Conventional Commits
  https://www.conventionalcommits.org/
  Used as a standard for writing clear, structured, and scalable commit messages. 

### Acknowledgements & Thank You
I began my studies at **Code Institute** in the autumn of 2023. Along the way, my family and I faced unexpected challenges that required me to put my own health and the well-being of my two sons first. 

I want to extend my deepest gratitude to **Code Institute**, my mentors Paul Thomas O’Riordan & Rory Patrick Sheridan for their flexibility, encouragement, and for giving me the opportunity to complete my education and reach my goal of becoming a **Full Stack Software Developer**.

