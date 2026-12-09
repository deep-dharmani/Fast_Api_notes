*When we are doing professional work with email accounts, password verification and sending important messages to users via email is a simple and easy method compared to sending messages to phone numbers. Therefore, we can easily send information through emails and implement this in our project.*

- *In the terminal, activate the virtual environment (`venv`) and then run the command:*
```bash
pip install fastapi-mail
```
- *In the utils folder, create a file named `mail.py` and, in it, first import the following items line by line:*
    - `from fastapi_mail import FastMail, MessageSchema, ConnectionConfig, MessageType`
    - `from typing import List`

- *Then create a variable named `conf` inside that scope and assign it as follows:*

```python
ConnectionConfig(
    MAIL_USERNAME = "username",
    MAIL_PASSWORD = "**********",
    MAIL_FROM = "test@email.com",
    MAIL_PORT = 587,
    MAIL_SERVER = "mail server",
    MAIL_FROM_NAME="Desired Name",
    MAIL_STARTTLS = True,
    MAIL_SSL_TLS = False,
    USE_CREDENTIALS = True,
    VALIDATE_CERTS = True
)
```
- *Now, open your Google account, go to the Manage account section, and search for `app password`,If that Google account has 2-Step Verification on, you will find it and open it, then give a name to your app and tap Create,It will generate a password; copy that exactly, write it down, and assign it to `MAIL_PASSWORD` in `conf` using double codes,In `MAIL_USERNAME` and `MAIL_FORM`, also using double codes, write your email name,In `MAIL_SERVER`, using codes, write `smtp.gmail.com`,In `MAIL_FROM_NAME`, using double codes, write your application name or the name of the thing for which you made that API.*

- Now we have to make a helper function that mail.py:
```python
async def simple_send(emails: List[str]):
    html = """<p>{write_that_massege_you_want_give_user}</p> """

    message = MessageSchema(
        subject="Fastapi-Mail module",
        recipients=emails,
        body=html,
        subtype=MessageType.html)

    fm = FastMail(conf)
    await fm.send_message(message)
    return {"msg":"mail has been sent successfully"}
```

- *Follow these steps to add email functionality to your existing route:*

    - Step 1: Open the route where you want to add the email feature.
    - Step 2: Convert the route function from def to async def.
    - Step 3: Add await before the controller function in the return statement.
    - Step 4: Open the controller file and import the email function at the top:
```python
from SRC.utils.mail import simple_send
```
-   - Step 5: Convert the controller function from def to async def.
    - Step 6: Inside the controller function, create a variable named res and call the email function:
```py
res = await simple_send([user.email])
```
-   - Step 7: Print the response to check whether the email function executed successfully:
```py
print(res)
```
-   - That's it! You have successfully added the email functionality to your route.

- *Now we add a feature so that our tasks run in the backend. The email‑sending operation should execute in the background, and the backend should immediately send a message to the frontend.*  
    - *To implement this, open `router.py` in the user‑feature folder.*  
    - *In the import line from `fastapi`, add `BackgroundTasks` using a comma.*  
    - *In the route function, add a parameter `bg_tasks:BackgroundTasks` (separated by a comma) and include it in the return statement.*  
    - *In the controller module, also import `BackgroundTasks`.*  
    - *Add the same parameter `bg_tasks:BackgroundTasks` to the controller function.*  
    - *Remove the previous `res` variable and replace its code with the line `bg_tasks.add_task(simple_send, [{the email address where you want to send the email}])`.*