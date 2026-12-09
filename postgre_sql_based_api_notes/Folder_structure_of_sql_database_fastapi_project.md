- *If we are working on a large application, we need to know how to structure the folders for a backend project.*

1. *First, create a folder for the project.*

2. *Inside that folder, create a `.env` file to store environment variables, data URLs, and other configuration items.*

3. Create a source folder named `src` to hold all of our code. *

4. *In the root folder (outside `src`), create `main.py` (or `code.py`; I prefer `main.py`). This file contains the main code for the app, where we import FastAPI, Uvicorn, and other packages, and define the root API logic. First, set up and install FastAPI completely.*

5. *Create a `.gitignore` file to exclude unnecessary files when pushing the project to GitHub.*

6. *Finally, create a `requirements.txt` file listing all dependencies and packages for the project.*

7. *Inside the `src` folder, create additional folders. The first folder, `utils`, will handle database connections and other utilities required by the app’s features.*

8. *In the `utils` folder, create the following files, which support other feature folders:*
* *`__init__.py`: It marks the directory as a module or package.*
* *`db.py`: Configures the database connection.*
* *`constant.py`: Defines values that are constant and should not be changed.*
* *`helpers.py`: Contains helper functions.*
* *`setting.py`: Provides the required configuration for the database connection.*

10. *Create additional folders for each feature of the project. Each feature folder should contain the same set of files:*
* *`models.py`: Defines the database tables.*
* *`router.py`: Declares all routes using decorators; all endpoints are defined here.*
* *`dtos.py`: Defines Data Transfer Objects, specifying the request body requirements for the feature.*
* *`controller.py`: Handles inserting data into the main SQL database.*
