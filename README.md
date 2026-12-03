# NOVA-Ecommerce-app

NOVA – Full-Stack E-Commerce Web Application
1. Project Overview
NOVA is a full-stack e-commerce web application developed to demonstrate how a modern online shopping platform works. The application allows customers to browse products, add products to a shopping cart, place orders, and view their order history. It also provides an administrator dashboard through which an authorized admin can manage products, monitor customer orders, and update order delivery statuses.

The project is designed as an academic and practical learning project. It brings together frontend development, backend programming, database management, REST API development, authentication, role-based authorization, and order processing in one application.

The application uses Python Flask for backend development, HTML, CSS, Bootstrap 5, and JavaScript for the frontend, and SQLAlchemy with SQLite as the default database solution. The database is created automatically when the application starts for the first time. SQLAlchemy also makes it possible to configure supported relational databases such as MySQL and PostgreSQL.
2. Problem Statement
Many small businesses need a simple and organized way to display products online and manage customer orders. Handling product details, customer information, stock availability, and order updates manually can become difficult as the number of customers and products increases.

This project addresses that need by providing a centralized web-based store. Customers can view available products and place orders through the website, while administrators can manage the product catalog and process orders from a dedicated dashboard.
3. Project Objectives
The main objectives of the NOVA E-Commerce Web Application are:
1. To develop a responsive and user-friendly online shopping website.
2. To display products with names, descriptions, prices, images, categories, and available stock.
3. To provide user registration, login, and logout functionality.
4. To implement separate access permissions for Admin and User roles.
5. To allow customers to add products to a cart and adjust quantities.
6. To provide a checkout process that validates product availability and creates customer orders.
7. To automatically reduce product stock after a successful order.
8. To allow users to view their own order history and current order status.
9. To allow administrators to add, edit, and delete products.
10. To allow administrators to view all customer orders and update order statuses.
11. To store application data in a database through SQLAlchemy.
12. To demonstrate communication between a frontend application and backend REST API endpoints.
4. Technologies Used
Frontend Technologies
- HTML5: Provides the structure and content of the web pages.
- CSS3: Controls the appearance, layout, spacing, colors, and responsive styling.
- Bootstrap 5: Provides responsive layout utilities, navigation components, forms, tables, and modal dialogs.
- JavaScript: Handles cart interactions, API requests, product rendering, authentication forms, and dynamic page updates.
- Google Fonts: Uses Manrope and DM Sans typography for the interface.
- Local Storage: Stores the shopping cart in the customer's browser.
Backend Technologies
- Python: Main programming language used for server-side application logic.
- Flask: Web framework used to create application routes and REST API endpoints.
- Flask-SQLAlchemy: Connects the Flask application to the database and maps Python classes to database tables.
- Werkzeug Security: Generates and verifies password hashes instead of storing plain-text passwords.
- Flask Sessions: Maintains the logged-in user's session.
Database
- SQLite: Default database. It is lightweight and does not require a separate database server.
- SQLAlchemy ORM: Provides database operations through Python models.
- MySQL / PostgreSQL: Alternative relational databases can be configured using a suitable SQLAlchemy connection URL and database driver.
5. Main Modules
5.1 Home Page and Product Catalog
The home page introduces the NOVA store and displays the available products. Each product card includes:
- Product image
- Product name
- Product description
- Product category
- Product price
- Available stock information
- Add-to-cart control
Customers can filter products by category, including Electronics, Lifestyle, Fashion, and Home. Product information is loaded dynamically from the backend API rather than being permanently written into the page.
5.2 User Registration
New customers can create an account by entering their name, email address, and password. The backend validates the required information and checks whether the email address is already registered.

Passwords are stored as secure password hashes using Werkzeug. After successful registration, the customer is logged in automatically.
5.3 User Login and Logout
Registered users can log in using their email address and password. The backend verifies the supplied credentials against the stored password hash. A Flask session is created after successful authentication.

Users can log out at any time. Logging out clears the current session.
5.4 Role-Based Access Control
The application supports two roles:

Admin
- Access the administrator dashboard.
- Add new products.
- Edit existing product details.
- Delete products.
- View all customer orders.
- Update order statuses.
User
- Browse the product catalog.
- Add products to the shopping cart.
- Place orders.
- View their own order history.
The backend checks the user's role before allowing protected administrator operations. Hiding an admin link in the frontend is not treated as the security check; the API itself enforces the admin permission.
5.5 Shopping Cart
The shopping cart allows customers to select products before checkout. Customers can:
- Add a product to the cart.
- Increase or decrease product quantity.
- Remove products from the cart.
- View the cart subtotal.
- Continue to checkout.
The cart is stored in browser Local Storage, so it remains available in that browser after a page refresh. Product prices and stock are checked again by the backend when the order is submitted.
5.6 Checkout and Order Creation
A logged-in customer can proceed to checkout after adding products to the cart. The checkout flow collects the customer's delivery name and address.

The backend validates the cart items, checks whether the requested quantities are available, calculates the order total using database product prices, creates the order and its order items, and reduces the available stock.

The order and stock changes are committed together. If validation fails, the transaction is rolled back and an error message is returned.

Payment note: The current project creates an order but does not connect to a real payment gateway. No card, UPI, or banking payment is collected.
5.7 Order Tracking
Customers can open the My Orders page to see their previous orders. Each order displays:
- Order ID
- Order date and time
- Purchased products
- Product quantities
- Item prices
- Total order amount
- Delivery address
- Current order status
The supported order statuses are:
1. Processing – The order has been received and is being prepared.
2. Shipped – The order has been dispatched.
3. Delivered – The order has been delivered.
4. Cancelled – The order has been cancelled.
A normal user can only retrieve their own orders. An administrator can view all orders.
5.8 Admin Product Management
The admin dashboard provides product management functionality. An administrator can create a product by entering its name, description, price, stock quantity, category, and image URL.

The administrator can also edit an existing product or delete it from the catalog. Product changes are saved in the database and are reflected in the public product catalog.
5.9 Admin Order Management
The administrator can view customer orders and their details. The admin can change an order's status using the available status options. The updated status is saved in the database and becomes visible on the customer's order history page.
6. Application Workflow
Customer Workflow
1. The customer opens the NOVA website.
2. The customer browses the product catalog.
3. The customer filters products by category if required.
4. The customer adds selected products to the shopping cart.
5. The customer signs in or creates an account.
6. The customer opens the cart and continues to checkout.
7. The customer enters delivery information.
8. The backend validates the products and available stock.
9. The system creates the order and updates product stock.
10. The customer opens My Orders to view the order details and status.
Administrator Workflow
1. The administrator signs in using an admin account.
2. The administrator opens the Admin Dashboard.
3. The administrator adds, edits, or deletes products.
4. Customers can see the updated catalog.
5. When customers place orders, the administrator can view them.
6. The administrator updates order statuses as the order progresses.
7. Database Design
The application uses the following database tables.
User Table
Field	Description
id	Unique user identifier
name	Customer or administrator name
email	Unique email address
password_hash	Securely hashed password
role	User role: user or admin


Product Table
Field	Description
id	Unique product identifier
name	Product name
description	Product description
price	Product selling price
image	Product image URL
stock	Available quantity
category	Product category


Order Table
Field	Description
id	Unique order identifier
user_id	User who placed the order
customer_name	Name supplied for delivery
address	Delivery address
total	Total order amount
status	Current order status
created_at	Order creation date and time


OrderItem Table
Field	Description
id	Unique order-item identifier
order_id	Related order
product_id	Related product
product_name	Product name saved at order time
quantity	Quantity purchased
unit_price	Product price at order time


Relationships
- One user can place multiple orders.
- One order can contain multiple order items.
- Each order item refers to a product.
- An order belongs to the user who placed it.
The order item stores the product name and unit price at the time of purchase so the order record can retain the original purchase details if the product catalog is edited later.
```
8. Project Folder Structure
ecommerce_web_app/
│
├── app.py
│   └── Flask application, database models, page routes,
│       authentication, product APIs, and order APIs
│
├── requirements.txt
│   └── Python package dependencies
│
├── README.md
│   └── Project documentation and setup instructions
│
├── .env.example
│   └── Example environment configuration
│
├── .gitignore
│   └── Files excluded from version control
│
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── orders.html
│   └── admin.html
│
└── static/
    ├── css/
    │   └── style.css
    │
    └── js/
        ├── main.js
        ├── shop.js
        ├── auth.js
        ├── orders.js
        └── admin.js
```
The SQLite database file is generated automatically when the application is first started. It is not necessary to create the database manually for the default configuration.
9. Installation and Execution
System Requirements
- Windows, Linux, or macOS
- Python 3.10 or newer
- Visual Studio Code or another code editor
- A modern web browser
- Internet connection for the externally hosted Bootstrap and Google Fonts assets
Step 1: Extract the Project
Download the project ZIP file and extract it to a convenient location.
Step 2: Open the Project
Open Visual Studio Code, select File → Open Folder, and choose the extracted ecommerce_web_app folder.
Step 3: Open the Terminal
In VS Code, select Terminal → New Terminal.
Step 4: Create a Virtual Environment
py -m venv venv
Step 5: Activate the Virtual Environment
.\venv\Scripts\Activate.ps1
If PowerShell blocks script activation, use Command Prompt and run:
venv\Scripts\activate.bat
Step 6: Install Dependencies
pip install -r requirements.txt
Step 7: Run the Application
python app.py
Flask starts the local development server. The database tables and sample products are initialized automatically when the application starts for the first time.
Step 8: Open the Website
Open the following address in your browser:
http://127.0.0.1:5000
Keep the terminal running while using the website. Press Ctrl + C in the terminal to stop the server.
10. Demo Admin Account
The project creates a demo administrator account automatically if it does not already exist.
Email:    admin@shopdemo.com
Password: Admin@123
Use this account to test the Admin Dashboard and product/order management features.

For normal customer testing, use the Register page to create a separate user account.

Security warning: These are demonstration credentials. Change or remove the default admin account and use a strong secret key before deploying the project anywhere accessible to other people.
11. REST API Documentation
The backend exposes JSON API endpoints that the frontend JavaScript uses to communicate with the server.
HTTP Method	API Endpoint	Access	Description
GET	/api/products	Public	Retrieve all products
POST	/api/products	Admin	Add a product
PUT	/api/products/<id>	Admin	Update a product
DELETE	/api/products/<id>	Admin	Delete a product
POST	/api/register	Public	Create a user account
POST	/api/login	Public	Authenticate a user
POST	/api/logout	Session	Log out the current user
GET	/api/me	Public	Get the current session user
POST	/api/orders	Logged-in user	Place a new order
GET	/api/orders	Logged-in user	Retrieve permitted order history
PATCH	/api/orders/<id>	Admin	Update an order status


Example: Retrieve Products
Request:
GET /api/products
The response contains product records in JSON format, including each product's ID, name, description, price, image, stock, and category.
Example: Create an Order
Request:
POST /api/orders
Content-Type: application/json
Example body:
{
  "customer_name": "Sample Customer",
  "address": "Chennai, Tamil Nadu",
  "items": [
    {
      "product_id": 1,
      "quantity": 2
    }
  ]
}
The backend checks the user's login session, validates the requested products and quantities, calculates the total, saves the order, and updates stock.
12. Database Configuration
SQLite is configured by default and is recommended for the first run. No database server installation is required.

The database connection can be changed through the DATABASE_URL environment variable.
PostgreSQL Configuration
Install a PostgreSQL driver:
pip install "psycopg[binary]"
Set the database URL in PowerShell:
$env:DATABASE_URL="postgresql+psycopg://username:password@localhost:5432/ecommerce"
Create the ecommerce database in PostgreSQL before starting the application.
MySQL Configuration
Install the MySQL driver:
pip install pymysql
Set the database URL:
$env:DATABASE_URL="mysql+pymysql://username:password@localhost:3306/ecommerce"
Create the ecommerce database in MySQL before starting the application.

After configuring a different database, start the application again. Database schema migrations are not included in this starter project, so plan schema changes carefully if using an existing database.
13. Input Validation and Security Features
The project includes several basic security and validation measures:
- Passwords are stored as hashes rather than plain text.
- Login credentials are checked on the backend.
- Flask sessions maintain login state.
- Admin-only API routes verify the user's role.
- Users can retrieve only their own orders.
- Product price and stock values are validated.
- Checkout checks current stock on the server.
- Order creation and stock reduction are committed in a database transaction.
- SQLAlchemy ORM is used for database queries.
These measures are suitable as a foundation for learning. They do not make the project production-ready by themselves.
14. Testing the Application
Use the following manual test cases after starting the website.
Test	Action	Expected Result
Product listing	Open the home page	Products are displayed
Category filter	Select Electronics	Electronics products are shown
User registration	Register a new account	Account is created and user is logged in
User login	Sign in with valid credentials	User reaches the store
Invalid login	Enter an incorrect password	Error message is displayed
Add to cart	Click the plus button on a product	Cart quantity increases
Change quantity	Use plus/minus in the cart	Quantity and subtotal update
Checkout without login	Try checkout as a guest	User is redirected to login
Successful checkout	Submit a valid cart and address	Order is created
Stock validation	Request more items than available	Checkout is rejected
User order history	Open My Orders	User's orders are displayed
Admin login	Sign in with demo admin credentials	Admin access is available
Add product	Create a product from Admin	Product appears in catalog
Edit product	Change a product detail	Updated information is saved
Delete product	Delete a product	Product is removed
Update order	Change order status in Admin	New status is saved


15. Expected Outcome
After completing and running this project, learners should gain practical experience in:
- Designing a responsive multi-page frontend.
- Building a backend application using Python Flask.
- Creating and consuming REST API endpoints.
- Connecting a web application to a relational database.
- Designing database tables and relationships.
- Implementing user registration and login.
- Applying role-based access control.
- Managing products through CRUD operations.
- Implementing shopping cart and checkout workflows.
- Validating stock and calculating order totals.
- Tracking orders and updating delivery statuses.
- Organizing a full-stack project into reusable frontend and backend files.
16. Limitations of the Current Version
The current version is a functional academic/demo store, with the following limitations:
1. It does not include a real payment gateway such as Razorpay, Stripe, or PayPal.
2. The checkout flow asks for delivery information using browser prompts rather than a dedicated checkout form.
3. The shopping cart is stored in browser Local Storage and is not synchronized across devices.
4. Product images are provided through image URLs; there is no image upload feature.
5. Email verification, password reset, and order confirmation emails are not implemented.
6. There is no shipping carrier integration or live shipment tracking.
7. The application does not include automated unit or integration test suites.
8. The development server and default configuration are not intended for production deployment.
17. Future Enhancements
The project can be extended with the following features:
- Payment gateway integration with Razorpay or Stripe.
- Dedicated checkout page with address validation.
- Search, sorting, pagination, and advanced filters.
- Product reviews, ratings, and wishlists.
- Product image upload and cloud image storage.
- User profile and saved delivery addresses.
- Email and SMS order notifications.
- Invoice generation and downloadable receipts.
- Coupon codes, discounts, and promotional offers.
- Inventory alerts for low-stock products.
- Sales reports and analytics for administrators.
- Server-side persistent shopping carts.
- Database migrations using Flask-Migrate.
- Automated testing using pytest.
- Production deployment with HTTPS, secure cookies, CSRF protection, rate limiting, logging, and a production WSGI server.
18. Conclusion
The NOVA E-Commerce Web Application demonstrates the development of a basic full-stack online shopping platform. It combines a responsive user interface with a Flask backend and a relational database to support product browsing, user authentication, role-based access, cart management, checkout, inventory updates, and order tracking.

The project provides a practical foundation for understanding how frontend pages communicate with backend APIs, how application data is stored and retrieved from a database, and how different user roles interact with an online store. It can be used as a starting point for academic demonstrations, full-stack development practice, and further enhancements into a more complete e-commerce platform.
Project Name: NOVA – E-Commerce Web Application
Project Type: Full-Stack Web Application
Frontend: HTML5, CSS3, Bootstrap 5, JavaScript
Backend: Python Flask
Database: SQLite by default; MySQL and PostgreSQL configurable
ORM: Flask-SQLAlchemy
Default Local URL: http://127.0.0.1:5000
