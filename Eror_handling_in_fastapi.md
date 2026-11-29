**HTTP Exception**

- *By using `HTTPException` we can easily handle errors in FastAPI.*  
    1. *Import `FastAPI` and `HTTPException`.*  
    2. *In a route function, raise the exception before returning, e.g.:*

  ```python
  raise HTTPException(status_code=..., detail="...")
  ```

- *For unexpected errors that we cannot anticipate, use a `try`/`except` block.  
  In the `except` block, raise an `HTTPException` with an appropriate status code and detail.*

**Conclusion**

- *FastAPI offers three methods for error handling*:  
  1. *Pydantic validation* 
  2. *`HTTPException`*  
  3. *`try`/`except` blocks.*
