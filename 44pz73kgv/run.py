from routes import create_app

# 1. Create the application instance using your factory function
app = create_app()

# 2. Tell Python to run the server loop when this script executes
if __name__ == "__main__":
    app.run(port=5000)