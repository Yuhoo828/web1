from flask import Blueprint

api = Blueprint("auth", __name__, url_prefix="/auth")


@api.post("/login")
def login():
    return {
        "data": {
            "access_token": (
                "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJsb2dpblR5cGUiOiJsb2dpbiIsImxvZ2luSWQiOiJzeXNfdXNlcjoxIiwicm5TdHIiOiJzb0dvaWU5azZVc0NFMmt4ZTE2SXppWjVPd2w2RGJXaSIsImNsaWVudGlkIjoiZTVjZDdlNDg5MWJmOTVkMWQxOTIwNmNlMjRhN2IzMmUiLCJ0ZW5hbnRJZCI6IjAwMDAwMCIsInVzZXJJZCI6MSwidXNlck5hbWUiOiJhZG1pbiIsImRlcHRJZCI6MTAzLCJkZXB0TmFtZSI6IueglOWPkemDqOmXqCIsImRlcHRDYXRlZ29yeSI6IiJ9.URkj9aGpKMHXQtXAwuYz-woqLak3w_alRVK-J_VZRe8"
            ),
            "expire_in": 604800,
            "client_id": "e5cd7e4891bf95d1d19206ce24a7b32e",
        },
    }


@api.post("/logout")
def logout():
    return {
        "data": {
            "access_token": (
                "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJsb2dpblR5cGUiOiJsb2dpbiIsImxvZ2luSWQiOiJzeXNfdXNlcjoxIiwicm5TdHIiOiJzb0dvaWU5azZVc0NFMmt4ZTE2SXppWjVPd2w2RGJXaSIsImNsaWVudGlkIjoiZTVjZDdlNDg5MWJmOTVkMWQxOTIwNmNlMjRhN2IzMmUiLCJ0ZW5hbnRJZCI6IjAwMDAwMCIsInVzZXJJZCI6MSwidXNlck5hbWUiOiJhZG1pbiIsImRlcHRJZCI6MTAzLCJkZXB0TmFtZSI6IueglOWPkemDqOmXqCIsImRlcHRDYXRlZ29yeSI6IiJ9.URkj9aGpKMHXQtXAwuYz-woqLak3w_alRVK-J_VZRe8"
            ),
            "expire_in": 604800,
            "client_id": "e5cd7e4891bf95d1d19206ce24a7b32e",
        },
    }


@api.get("/tenant/list")
def tenant_list():
    return {
        "data": {
            "tenantEnabled": True,
            "voList": [{"tenantId": "000000", "companyName": "XXX有限公司"}],
        },
    }


@api.get("/code")
def code():
    return {
        "data": {
            "img": (
                "R0lGODlheAAoAOefAAAAAA0NDRYWFhwcHCIiIiYmJioqKi4uLjIyMjU1NTg4ODs7Oz09PUBAQEJCQkVFRUdHR0lJSU9PT1FRUVNTU1VVVVZWVlhYWFpaWlxcXF9fX2BgYGJiYmNjY2VlZWZmZmlpaWpqamxsbG1tbW5ubnFxcXJycnNzc3Z2dnd3d3h4eHl5eXp6en19fX5+fn9/f4CAgIGBgYKCgoODg4SEhIWFhYiIiImJiYqKiouLi4yMjI2NjY6Ojo+Pj5CQkJGRkZKSkpOTk5SUlJWVlZaWlpeXl5iYmJycnJ2dnZ6enp+fn6CgoKGhoaKioqOjo6SkpKWlpaenp6ioqKmpqaqqqqurq62tra6urq+vr7CwsLGxsbKysrS0tLW1tba2tre3t7m5ubq6uru7u7y8vL29vb6+vr+/v8HBwcLCwsPDw8TExMXFxcbGxsfHx8jIyMnJycrKysvLy83Nzc/Pz9DQ0NHR0dLS0tPT09TU1NXV1dfX19jY2NnZ2dra2tvb29zc3N7e3t/f3+Dg4OHh4eLi4uPj4+Tk5OXl5ejo6Onp6erq6uvr6+zs7O3t7e7u7u/v7/Dw8PHx8fLy8vPz8/T09PX19fb29vf39/j4+Pn5+fr6+vv7+/z8/P39/f7+/v///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////yH5BAEKAP8ALAAAAAB4ACgAAAj+AD8JHEiwoMGDCBMqXMiwocOHECNKnEixosWLGDNq3Mixo8ePIEOKHEmypMmTKFOqXMly4ZxEDA91mnipUCWEju4warnwEpSfUJjUOUgJgJSFjAAcmbgHgByEaAC44alwEoCrVztw4lQQDwA7C7tIxUq27NUfBJs+PVgFwCGqCa2O+aSJQJQTWD5t4sIXBoAnfPmKKcjJwghKTRIrFgEgiOLEaNI6FcjJrOW1cOV++gOgjxsAeyxZxiqhYBypB68AgJlQrUBPY2KPETMghGzZiOAK1NzlgKZPQS5kEhjVj8JOHRz8RhSnefMbAMA4jwNWMmaCjgDM1X1Q8wogAh3+PTBOqcGKhWwARBFYZjTZDgI3CRHSAgCK+ZI+qXBPgvtu7ZUEAMdAv33ChGUQEDSJAwBowd5qA6nG2icdwEeXZY3oN4IfHHbohwf9+ScXHQBAUlAaV13gxopumJDgQEZc5eAn7U0o4UAVFuTaQCrEcJAKIXInVyEBXLdHAB7EcAJBQrz4iRoANNDgg2bYYSUPAFRppQQWDrSjQPuNFqRumilhASBYORHCIkJssMebe7Tw4iYKCHDajO25l5WOk/G4wiSABjpJCWNmpt0nhQCgBhdWAFAGV0KY5SQXXSwyJY0QCnSjQDlaR5AKLFQi6qiVmFAoVZp5YsAXn4hWhkD+Qiw5UJMDVcKJpXhm+kmjE3bqZZ9g8uffJ5p9MoISrToKq6ywOikQrg9OSAUAi+DYpUBf6uejQUAOW+wNNST76ieRluXsJ9BiqicA136SbZiWncpTsSAQIS6sGdChLx0pnJsuc9NZwMB01PEJBx4ycKVCCo007HAjJMjbklxuQAFAGPeSyyy5/k7ZiRIzFBhgEQvpAUABVzmi7Y8SsyRXFAP0gEnGsTLZ8Yx1AKDDJZ+AAQAdCHWyRxIJAHAAFIkgsC5WXBm6Xa3KaizQIHV4gEFB6X6yxgAXrEHAC54gtMkCAFxAhiWaVqG2D0yoXcUQSLhdxUxOExRJDAB8kBv1ESkI1AYBFZyB9aUCCcIgAF7chBAZdtBdECETjJCfJiJcwMewxB4qECUaXHBHDghwQQlDWReyAwAWSABAAC6IIQgkjiekiRcCHDCVQHlEAIATBZKp+ScuCGDIJ56IgQACNSSBBRZTLMFDCjM/26AiVnAAAAFbZNLJH05IedUAGuAQvUF2ZAAACRMKJIkNAJRgou9Pe5EFQZV4QcMGBRCQwAMX4EAQrpLgnxceUZBNBOINV9hBBjBGFAo0AA2xG0gnVFMduGTCC4EYiCc2IRFOPAJtkAibRRQxOoW8BXMoTKEKV8jCFrrwhTCMoQxnSMMa2hAiAQEAOw=="
            )
        }
    }
