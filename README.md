# E-Commerce Web Application

A Flask e-commerce backend organized into authentication, product, cart, and order blueprints. The application uses Flask-Login for session management and MongoDB collections for user data.

## Architecture

- `app.py` creates the Flask app, enables CORS, configures Flask-Login, and registers the application blueprints.
- `routes/auth.py` handles authentication routes.
- `routes/products.py` handles product routes.
- `routes/cart.py` handles cart routes.
- `routes/orders.py` handles order routes.
- `models/` contains the data-access and user model code.
- `config.py` contains application configuration.

## Local setup

1. Create and activate a Python virtual environment.
2. Install dependencies from `requirements.txt`.
3. Configure the MongoDB connection and Flask secret through the application's configuration.
4. Start the development server with `python app.py`.
5. Test registration, login, product browsing, cart operations, and order flows.

## Security notes

The current development entry point includes an admin bootstrap with sample credentials. Replace those credentials, move secrets into environment variables, and disable Flask debug mode before deployment. Restrict CORS to the frontend origin required by the deployed application.

## Suggested regression checks

- Anonymous users cannot access protected account actions.
- Users cannot view or modify another user's cart or orders.
- Product IDs that do not exist return a controlled error.
- Order creation validates the cart and the requested quantities before persisting an order.
