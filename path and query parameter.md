*1. Path parameter:*  

* *Used after the endpoint of a FastAPI route, a path parameter retrieves the response for a specific resource. For example, if an API provides information about students in a school, each student can be accessed by their unique ID. The client supplies the ID after the endpoint, separated by a slash, and FastAPI returns the data for that student.*  

*2. Query parameter:*  

* *A query parameter is appended to the URL after a question‑mark (?). Unlike path parameters, which are part of the URL path, query parameters provide additional instructions to customize the response. If a user does not pass any query, we can set a default in that form `limit : int : default_value`.*  

*In summary:*  
* *Path parameters identify a specific resource, while query parameters are used for filtering or customizing the returned data. See an example program at https://github.com/deep-dharmani/Fast_Api_notes/blob/main/practice_projects/stuedent_info.py.*